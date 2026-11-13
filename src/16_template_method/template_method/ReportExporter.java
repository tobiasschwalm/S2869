package template_method;

import java.util.List;

public abstract class ReportExporter {

    public final void export() {
        // TODO: Exportablauf aus den Einzelschritten zusammensetzen
        throw new UnsupportedOperationException("TODO");
    }

    private List<String> readData() {
        return List.of("Umsatz: 12.400 EUR", "Bestellungen: 87", "Retouren: 3");
    }

    protected abstract String formatData(List<String> data);

    protected abstract void writeOutput(String content);
}
