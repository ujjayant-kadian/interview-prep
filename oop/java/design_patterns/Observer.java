import java.util.*;

/**
 * Observer Pattern
 *
 * Defines a one-to-many dependency so that when one object changes state,
 * all dependents are notified automatically.
 */
public class Observer {

    // --- Observer interface ---

    interface EventListener {
        void update(String event, Map<String, Object> data);
    }

    // --- Event manager ---

    static class EventManager {
        private final Map<String, List<EventListener>> listeners = new HashMap<>();

        public void subscribe(String event, EventListener listener) {
            listeners.computeIfAbsent(event, k -> new ArrayList<>()).add(listener);
        }

        public void unsubscribe(String event, EventListener listener) {
            List<EventListener> list = listeners.get(event);
            if (list != null) list.remove(listener);
        }

        public void notify(String event, Map<String, Object> data) {
            for (EventListener listener : listeners.getOrDefault(event, List.of())) {
                listener.update(event, data);
            }
        }
    }

    // --- Concrete observers ---

    static class EmailAlert implements EventListener {
        @Override
        public void update(String event, Map<String, Object> data) {
            System.out.println("[Email] Event '" + event + "': " + data);
        }
    }

    static class LogObserver implements EventListener {
        @Override
        public void update(String event, Map<String, Object> data) {
            System.out.println("[Log] " + event + " -> " + data);
        }
    }

    // --- Subject ---

    static class Store {
        final EventManager events = new EventManager();
        private final Map<String, Integer> inventory = new HashMap<>();

        public void addItem(String item, int qty) {
            inventory.merge(item, qty, Integer::sum);
            events.notify("item_added", Map.of("item", item, "qty", qty));
        }

        public void removeItem(String item, int qty) {
            if (inventory.getOrDefault(item, 0) >= qty) {
                inventory.merge(item, -qty, Integer::sum);
                events.notify("item_removed", Map.of("item", item, "qty", qty));
            }
        }
    }

    public static void main(String[] args) {
        Store store = new Store();
        store.events.subscribe("item_added", new EmailAlert());
        store.events.subscribe("item_added", new LogObserver());
        store.events.subscribe("item_removed", new LogObserver());

        store.addItem("Widget", 10);
        store.removeItem("Widget", 3);
    }
}
