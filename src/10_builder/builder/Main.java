package builder;

public class Main {

    public static void main(String[] args) {
        Query query = new QueryBuilder("users")
                .where("role = ?", "ADMIN")
                .where("age >= ?", 18)
                .orderBy("name")
                .build();
        System.out.println("SQL:       " + query.sql());
        System.out.println("Parameter: " + query.params());
    }
}
