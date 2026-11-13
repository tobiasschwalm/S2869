package template_method;

import java.util.List;

public class PdfReportExporter extends ReportExporter {

    @Override
    protected String formatData(List<String> data) {
        // TODO: PDF-Format: je Eintrag eine Zeile mit Präfix "[PDF] "
        throw new UnsupportedOperationException("TODO");
    }

    @Override
    protected void writeOutput(String content) {
        // TODO: auf der Konsole ausgeben, eingeleitet mit "Schreibe PDF:"
        throw new UnsupportedOperationException("TODO");
    }
}
