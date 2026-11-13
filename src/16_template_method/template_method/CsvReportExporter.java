package template_method;

import java.util.List;

public class CsvReportExporter extends ReportExporter {

    @Override
    protected String formatData(List<String> data) {
        // TODO: CSV-Format: alle Einträge in einer Zeile, durch Komma getrennt
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    protected void writeOutput(String content) {
        // TODO: auf der Konsole ausgeben, eingeleitet mit "Schreibe CSV:"
        throw new UnsupportedOperationException("TODO");
    }
}
