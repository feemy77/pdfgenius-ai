import { useRef, useState } from "react";

export default function PdfUploader({ onUpload, isUploading }) {
  const inputRef = useRef(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [isDragging, setIsDragging] = useState(false);

  function handleFile(file) {
    if (!file) return;
    if (!file.name.toLowerCase().endsWith(".pdf")) {
      alert("Please select a PDF file.");
      return;
    }
    setSelectedFile(file);
  }

  function handleDrop(event) {
    event.preventDefault();
    setIsDragging(false);
    handleFile(event.dataTransfer.files[0]);
  }

  return (
    <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
      <div
        onClick={() => inputRef.current.click()}
        onDragOver={(event) => {
          event.preventDefault();
          setIsDragging(true);
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={handleDrop}
        className={`cursor-pointer rounded-xl border-2 border-dashed p-10 text-center transition ${
          isDragging
            ? "border-indigo-500 bg-indigo-50"
            : "border-slate-300 hover:border-indigo-400 hover:bg-slate-50"
        }`}
      >
        <div className="text-4xl mb-3">📄</div>
        <p className="font-semibold text-slate-700">
          Drag and drop your PDF here
        </p>
        <p className="text-sm text-slate-500 mt-1">
          or click to browse (max 25 MB)
        </p>
        <input
          ref={inputRef}
          type="file"
          accept="application/pdf,.pdf"
          className="hidden"
          onChange={(event) => handleFile(event.target.files[0])}
        />
      </div>

      {selectedFile && (
        <div className="mt-4 flex items-center justify-between gap-4 rounded-lg bg-slate-50 px-4 py-3">
          <div className="min-w-0">
            <p className="truncate font-medium text-slate-700">
              {selectedFile.name}
            </p>
            <p className="text-sm text-slate-500">
              {(selectedFile.size / (1024 * 1024)).toFixed(2)} MB
            </p>
          </div>
          <button
            onClick={() => onUpload(selectedFile)}
            disabled={isUploading}
            className="shrink-0 rounded-lg bg-indigo-600 px-5 py-2 font-medium text-white hover:bg-indigo-700 disabled:opacity-50"
          >
            {isUploading ? "Uploading..." : "Upload PDF"}
          </button>
        </div>
      )}
    </div>
  );
}