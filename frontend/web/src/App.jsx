import { useState } from "react";
import PdfUploader from "./components/PdfUploader";
import {
  uploadPdf,
  convertPdfToText,
  fetchTextFile,
  getDownloadUrl,
} from "./services/api";

export default function App() {
  const [uploadedFile, setUploadedFile] = useState(null);
  const [textResult, setTextResult] = useState(null);
  const [textPreview, setTextPreview] = useState("");
  const [isUploading, setIsUploading] = useState(false);
  const [isConverting, setIsConverting] = useState(false);
  const [error, setError] = useState("");

  async function handleUpload(file) {
    setError("");
    setTextResult(null);
    setTextPreview("");
    setIsUploading(true);
    try {
      const data = await uploadPdf(file);
      setUploadedFile(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsUploading(false);
    }
  }

  async function handleConvertToText() {
    if (!uploadedFile) return;
    setError("");
    setIsConverting(true);
    try {
      const result = await convertPdfToText(uploadedFile.saved_filename);
      setTextResult(result);
      const text = await fetchTextFile(result.output_filename);
      setTextPreview(text);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsConverting(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-100">
      <header className="bg-white border-b border-slate-200">
        <div className="max-w-4xl mx-auto px-6 py-4">
          <h1 className="text-2xl font-bold text-indigo-600">PDFGenius AI</h1>
          <p className="text-sm text-slate-500">
            Edit, convert and understand your PDFs
          </p>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-6 py-8 space-y-6">
        <PdfUploader onUpload={handleUpload} isUploading={isUploading} />

        {error && (
          <div className="rounded-lg border border-red-200 bg-red-50 px-4 py-3 text-red-700">
            {error}
          </div>
        )}

        {uploadedFile && (
          <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
            <div className="flex items-center justify-between gap-4 flex-wrap">
              <div>
                <p className="text-sm text-green-600 font-medium">
                  ✓ {uploadedFile.message}
                </p>
                <p className="font-semibold text-slate-800 mt-1">
                  {uploadedFile.original_filename}
                </p>
                <p className="text-sm text-slate-500">
                  {uploadedFile.file_size_mb} MB
                </p>
              </div>
              <button
                onClick={handleConvertToText}
                disabled={isConverting}
                className="rounded-lg bg-slate-900 px-5 py-2 font-medium text-white hover:bg-slate-700 disabled:opacity-50"
              >
                {isConverting ? "Extracting..." : "Extract Text"}
              </button>
            </div>
          </div>
        )}

        {textResult && (
          <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
            <div className="flex items-center justify-between gap-4 flex-wrap mb-4">
              <div>
                <h2 className="font-semibold text-slate-800">Extracted Text</h2>
                <p className="text-sm text-slate-500">
                  {textResult.total_pages} pages ·{" "}
                  {textResult.extracted_characters} characters
                </p>
              </div>
              <a
                href={getDownloadUrl(textResult.output_filename)}
                className="rounded-lg bg-indigo-600 px-5 py-2 font-medium text-white hover:bg-indigo-700"
              >
                Download .txt
              </a>
            </div>
            <pre className="max-h-96 overflow-auto whitespace-pre-wrap rounded-lg bg-slate-50 p-4 text-sm text-slate-700">
              {textPreview}
            </pre>
          </div>
        )}
      </main>
    </div>
  );
}