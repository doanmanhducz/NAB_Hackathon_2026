import com.sun.source.tree.*;
import com.sun.source.util.*;
import javax.tools.*;
import java.io.*;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.*;

// Parse in-memory files only. No attribution, annotation processing or project classpath.
class SpringMap {
    static void emit(Object... fields) {
        var row = new StringJoiner("\t");
        for (var field : fields) {
            String s = field.toString();
            if (s.matches("(?s).*?[\\t\\r\\n].*")) throw new IllegalArgumentException("Invalid field");
            row.add(s);
        }
        System.out.println(row);
    }

    static String name(AnnotationTree a) {
        String n = a.getAnnotationType().toString();
        return n.substring(n.lastIndexOf('.') + 1);
    }

    static String arg(AnnotationTree a, String key) {
        for (var expr : a.getArguments()) {
            if (expr instanceof AssignmentTree pair) {
                if (!pair.getVariable().toString().equals(key)) continue;
                expr = pair.getExpression();
            } else if (!key.equals("value")) continue;
            if (key.equals("method")) return expr.toString().replaceFirst("^RequestMethod\\.", "");
            if (expr instanceof LiteralTree literal && literal.getValue() instanceof String s
                    && s.matches("[a-zA-Z0-9_/{.}:~-]*")) return s;
            return null;
        }
        return "";
    }

    static String path(AnnotationTree a) {
        String p = arg(a, "path");
        return "".equals(p) ? arg(a, "value") : p;
    }

    public static void main(String[] args) throws Exception {
        var input = new DataInputStream(System.in);
        var sources = new ArrayList<JavaFileObject>();
        while (true) {
            int length = input.readInt();
            if (length < 0) break;
            String code = new String(input.readNBytes(length), StandardCharsets.UTF_8);
            sources.add(new SimpleJavaFileObject(URI.create("mem:///F" + sources.size() + ".java"), JavaFileObject.Kind.SOURCE) {
                public CharSequence getCharContent(boolean ignore) { return code; }
            });
        }
        var diagnostics = new DiagnosticCollector<JavaFileObject>();
        var task = (JavacTask) ToolProvider.getSystemJavaCompiler().getTask(null, null, diagnostics,
                List.of("-proc:none"), null, sources);
        var positions = Trees.instance(task).getSourcePositions();
        for (var unit : task.parse()) {
            String file = unit.getSourceFile().getName().replaceAll("[^0-9]", "");
            String pkg = unit.getPackageName() == null ? "" : unit.getPackageName() + ".";
            for (var decl : unit.getTypeDecls()) if (decl instanceof ClassTree cls) {
                String owner = pkg + cls.getSimpleName();
                String prefix = "";
                boolean controller = false;
                for (var a : cls.getModifiers().getAnnotations()) {
                    if (name(a).equals("RequestMapping")) prefix = path(a);
                    if (Set.of("Controller", "RestController").contains(name(a))) controller = true;
                }
                var fields = new HashMap<String,String>();
                fields.put("this", owner);
                for (var m : cls.getMembers()) if (m instanceof VariableTree v)
                    fields.put(v.getName().toString(), v.getType().toString().split("<")[0]);
                for (var m : cls.getMembers()) if (m instanceof MethodTree method && method.getReturnType() != null) {
                    var params = new StringJoiner(",", "(", ")");
                    for (var p : method.getParameters()) params.add(p.getType().toString().replaceAll("\\s+", ""));
                    String id = owner + "." + method.getName() + params;
                    long start = positions.getStartPosition(unit, m);
                    long line = unit.getLineMap().getLineNumber(start);
                    emit(file, line, "fn", id, unit.getLineMap().getLineNumber(positions.getEndPosition(unit, m)-1));
                    for (var a : method.getModifiers().getAnnotations()) if (name(a).endsWith("Mapping")) {
                        String verb = name(a).equals("RequestMapping") ? arg(a, "method") :
                                name(a).replaceFirst("Mapping$", "").toUpperCase(Locale.ROOT);
                        String sub = path(a);
                        if (!controller || prefix == null || sub == null || verb == null || !verb.matches("GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS"))
                            emit(file, line, "unknown", id);
                        else emit(file, line, "route", id, owner, verb, ("/" + prefix + "/" + sub).replaceAll("/+", "/").replaceFirst("(?<=.)/$", ""));
                    }
                    new TreeScanner<Void,Void>() {
                        public Void visitMethodInvocation(MethodInvocationTree call, Void unused) {
                            String s = call.getMethodSelect().toString();
                            int dot = s.lastIndexOf('.');
                            String type = fields.get(dot < 0 ? "this" : s.substring(0,dot).replaceFirst("^this\\.", ""));
                            long at = unit.getLineMap().getLineNumber(positions.getStartPosition(unit, call));
                            if (type == null) emit(file, at, "unknown", id);
                            else emit(file, at, "call", id, type + "." + s.substring(dot+1));
                            return super.visitMethodInvocation(call, unused);
                        }
                    }.scan(method.getBody(), null);
                }
            }
        }
        for (var d : diagnostics.getDiagnostics()) if (d.getKind() == Diagnostic.Kind.ERROR)
            throw new IllegalArgumentException("Java syntax error at " + d.getSource().getName() + ":" + d.getLineNumber());
    }
}
