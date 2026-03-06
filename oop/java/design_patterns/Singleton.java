/**
 * Singleton Pattern
 *
 * Ensures a class has only one instance and provides a global point of access.
 * This implementation uses the enum approach (effective Java / Josh Bloch style),
 * which is thread-safe and serialization-proof.
 */
public class Singleton {

    // --- Enum-based Singleton (preferred) ---

    public enum DatabaseConnection {
        INSTANCE;

        private String connectionString = "default";
        private boolean connected = false;

        public void configure(String connectionString) {
            this.connectionString = connectionString;
        }

        public void connect() {
            this.connected = true;
            System.out.println("Connected to " + connectionString);
        }

        public void disconnect() {
            this.connected = false;
            System.out.println("Disconnected");
        }

        public boolean isConnected() {
            return connected;
        }
    }

    // --- Classic double-checked locking Singleton (alternative) ---

    private static volatile Singleton instance;
    private final String name;

    private Singleton(String name) {
        this.name = name;
    }

    public static Singleton getInstance(String name) {
        if (instance == null) {
            synchronized (Singleton.class) {
                if (instance == null) {
                    instance = new Singleton(name);
                }
            }
        }
        return instance;
    }

    public static void main(String[] args) {
        // Enum singleton
        DatabaseConnection db = DatabaseConnection.INSTANCE;
        db.configure("postgres://localhost/mydb");
        db.connect();

        // Classic singleton
        Singleton s1 = Singleton.getInstance("first");
        Singleton s2 = Singleton.getInstance("second");
        System.out.println("Same instance: " + (s1 == s2));       // true
        System.out.println("Name: " + s2.name);                   // first
    }
}
