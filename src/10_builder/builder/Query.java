package builder;

import java.util.List;

public record Query(String sql, List<Object> params) {
}
