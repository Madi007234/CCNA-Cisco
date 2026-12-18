import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.regex.Pattern;

public class SwitchLab {
    private static final Pattern MAC = Pattern.compile("[0-9a-f]{2}(:[0-9a-f]{2}){5}");
    private static final Pattern PORT = Pattern.compile("[A-Za-z0-9/.-]{1,24}");
    private record Key(int vlan, String mac) {}
    private final Map<Key, String> learned = new HashMap<>();

    String forward(int vlan, String ingress, String source, String destination) {
        if (vlan < 1 || vlan > 4094 || !PORT.matcher(ingress).matches()) {
            throw new IllegalArgumentException("Expected VLAN 1-4094 and a valid port label");
        }
        String src = mac(source);
        String dst = mac(destination);
        if (multicast(src) || src.equals("00:00:00:00:00:00")) {
            throw new IllegalArgumentException("Expected a nonzero unicast source MAC");
        }
        learned.put(new Key(vlan, src), ingress);
        String egress = multicast(dst) ? null : learned.get(new Key(vlan, dst));
        if (egress == null) return "FLOOD VLAN " + vlan + " except " + ingress;
        if (egress.equals(ingress)) return "FILTER on " + ingress;
        return "FORWARD " + egress;
    }

    private static boolean multicast(String mac) {
        return (Integer.parseInt(mac.substring(0, 2), 16) & 1) != 0;
    }

    private static String mac(String value) {
        String normalized = value.toLowerCase(Locale.ROOT);
        if (!MAC.matcher(normalized).matches()) throw new IllegalArgumentException("Invalid MAC");
        return normalized;
    }

    private static void expect(String expected, String actual) {
        if (!expected.equals(actual)) {
            throw new AssertionError("Expected " + expected + ", got " + actual);
        }
    }

    private static void test() {
        String a = "02:00:00:00:00:01";
        String b = "02:00:00:00:00:02";
        String c = "02:00:00:00:00:03";
        SwitchLab lab = new SwitchLab();
        expect("FLOOD VLAN 10 except p1", lab.forward(10, "p1", a, b));
        expect("FORWARD p1", lab.forward(10, "p2", b, a));
        expect("FLOOD VLAN 20 except p3", lab.forward(20, "p3", b, a));
        expect("FILTER on p1", lab.forward(10, "p1", c, a));
        expect("FLOOD VLAN 10 except p4", lab.forward(10, "p4", a, "ff:ff:ff:ff:ff:ff"));
        expect("FORWARD p4", lab.forward(10, "p2", b, a));
        try {
            lab.forward(10, "p1", "01:00:5e:00:00:01", b);
            throw new AssertionError("Accepted a multicast source");
        } catch (IllegalArgumentException expected) {
            System.out.println("7 switch checks passed");
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length == 1 && args[0].equals("--test")) {
            test();
            return;
        }
        if (args.length != 0) throw new IllegalArgumentException("Use --test or read frames from stdin");
        SwitchLab lab = new SwitchLab();
        try (var reader = new BufferedReader(new InputStreamReader(System.in))) {
            String line;
            while ((line = reader.readLine()) != null) {
                line = line.strip();
                if (line.isEmpty() || line.startsWith("#")) continue;
                String[] parts = line.split("\\s+");
                if (parts.length != 4) throw new IllegalArgumentException("Expected VLAN PORT SOURCE DESTINATION");
                System.out.println(lab.forward(Integer.parseInt(parts[0]), parts[1], parts[2], parts[3]));
            }
        }
    }
}
