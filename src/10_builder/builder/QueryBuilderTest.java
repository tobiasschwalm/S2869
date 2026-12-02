package builder;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertSame;

import java.util.List;
import org.junit.jupiter.api.Test;

class QueryBuilderTest {

    @Test
    void withoutFilterHasNoWhere() {
        Query query = new QueryBuilder("users").build();
        assertEquals("SELECT * FROM users", query.sql());
        assertEquals(List.of(), query.params());
    }

    @Test
    void singleFilter() {
        Query query = new QueryBuilder("users").where("role = ?", "ADMIN").build();
        assertEquals("SELECT * FROM users WHERE role = ?", query.sql());
        assertEquals(List.of("ADMIN"), query.params());
    }

    @Test
    void twoFiltersAreJoinedWithAnd() {
        Query query = new QueryBuilder("users")
                .where("role = ?", "ADMIN")
                .where("age >= ?", 18)
                .build();
        assertEquals("SELECT * FROM users WHERE role = ? AND age >= ?", query.sql());
        assertEquals(List.of("ADMIN", 18), query.params());
    }

    @Test
    void orderByWithoutFilter() {
        Query query = new QueryBuilder("users").orderBy("name").build();
        assertEquals("SELECT * FROM users ORDER BY name", query.sql());
    }

    @Test
    void orderByStaysAtTheEnd() {
        Query query = new QueryBuilder("users")
                .orderBy("name")
                .where("role = ?", "ADMIN")
                .build();
        assertEquals("SELECT * FROM users WHERE role = ? ORDER BY name", query.sql());
        assertEquals(List.of("ADMIN"), query.params());
    }

    @Test
    void stepsReturnSameBuilder() {
        QueryBuilder builder = new QueryBuilder("users");
        assertSame(builder, builder.where("role = ?", "ADMIN"));
        assertSame(builder, builder.orderBy("name"));
    }

    @Test
    void laterStepsDoNotChangeBuiltQuery() {
        QueryBuilder builder = new QueryBuilder("users").where("role = ?", "ADMIN");
        Query first = builder.build();
        builder.where("age >= ?", 18);
        builder.build();
        assertEquals("SELECT * FROM users WHERE role = ?", first.sql());
        assertEquals(List.of("ADMIN"), first.params());
    }
}
