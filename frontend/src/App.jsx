
import { useState, useRef } from 'react';
import { Upload, X, Search, Image as ImageIcon, Loader2 } from 'lucide-react';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const fileInputRef = useRef(null);

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      setSelectedFile(file);
      setPreviewUrl(URL.createObjectURL(file));
      setResults([]);
      setError(null);
    }
  };

  const clearSelection = () => {
    setSelectedFile(null);
    setPreviewUrl(null);
    setResults([]);
    setError(null);
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  const handleSearch = async () => {
    if (!selectedFile) return;

    setLoading(true);
    setError(null);

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await fetch(`${API_URL}/search`, {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Search failed');
      }

      const data = await response.json();
      setResults(data.results);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900 font-sans">
      <header className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="bg-indigo-600 p-2 rounded-lg text-white">
              <ImageIcon size={20} />
            </div>
            <h1 className="text-xl font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
              Visual Product Matcher
            </h1>
          </div>

        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Upload Section */}
          <div className="lg:col-span-1 space-y-6">
            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
              <h2 className="text-lg font-semibold mb-4 text-gray-800">1. Upload Image</h2>

              {!previewUrl ? (
                <div
                  onClick={() => fileInputRef.current?.click()}
                  className="border-2 border-dashed border-gray-300 rounded-xl p-8 hover:border-indigo-500 hover:bg-indigo-50 transition-all cursor-pointer flex flex-col items-center text-center group"
                >
                  <div className="bg-indigo-100 p-4 rounded-full mb-4 group-hover:bg-indigo-200 transition-colors">
                    <Upload className="text-indigo-600 w-8 h-8" />
                  </div>
                  <p className="font-medium text-gray-700">Click to upload product image</p>
                  <p className="text-sm text-gray-500 mt-1">Supports JPG, PNG</p>
                  <input
                    type="file"
                    ref={fileInputRef}
                    onChange={handleFileSelect}
                    accept="image/*"
                    className="hidden"
                  />
                </div>
              ) : (
                <div className="relative group">
                  <div className="aspect-square w-full rounded-xl overflow-hidden bg-gray-100 border border-gray-200">
                    <img src={previewUrl} alt="Query" className="w-full h-full object-cover" />
                  </div>
                  <button
                    onClick={clearSelection}
                    className="absolute top-2 right-2 p-2 bg-black/50 hover:bg-black/70 text-white rounded-full transition-colors opacity-0 group-hover:opacity-100"
                  >
                    <X size={16} />
                  </button>
                </div>
              )}

              <button
                onClick={handleSearch}
                disabled={!selectedFile || loading}
                className="w-full mt-6 py-3 px-4 bg-indigo-600 hover:bg-indigo-700 disabled:bg-indigo-300 text-white rounded-xl font-medium transition-all shadow-md shadow-indigo-200 flex items-center justify-center gap-2"
              >
                {loading ? <Loader2 className="animate-spin" size={20} /> : <Search size={20} />}
                {loading ? 'Analyzing Features...' : 'Find Matches'}
              </button>

              {error && (
                <div className="mt-4 p-3 bg-red-50 text-red-700 text-sm rounded-lg border border-red-100">
                  {error}
                </div>
              )}
            </div>

            <div className="bg-gradient-to-br from-indigo-50 to-purple-50 rounded-2xl p-6 border border-indigo-100 text-sm text-indigo-900">
              <h3 className="font-semibold mb-2">How it works</h3>
              <ul className="space-y-2 list-disc pl-4 text-indigo-800/80">
                <li>Upload an image of a shoe, watch, etc.</li>
                <li>AI (ResNet50) extracts visual features.</li>
                <li>We search our database for similar items.</li>
                <li>Results are ranked by visual similarity.</li>
              </ul>
            </div>
          </div>

          {/* Results Section */}
          <div className="lg:col-span-2">
            <h2 className="text-lg font-semibold mb-4 text-gray-800 flex items-center justify-between">
              <span>2. Similar Products</span>
              {results.length > 0 && (
                <span className="text-sm font-normal text-gray-500 bg-gray-100 px-3 py-1 rounded-full">
                  {results.length} matches found
                </span>
              )}
            </h2>

            {results.length === 0 && !loading ? (
              <div className="bg-white rounded-2xl border border-gray-100 p-12 text-center text-gray-400">
                <div className="mx-auto w-16 h-16 bg-gray-50 rounded-full flex items-center justify-center mb-4">
                  <ImageIcon className="w-8 h-8 opacity-50" />
                </div>
                <p>Upload an image to see results here</p>
              </div>
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-2 xl:grid-cols-3 gap-6">
                {results.map((item) => (
                  <div key={item.id} className="bg-white group rounded-xl shadow-sm hover:shadow-md border border-gray-100 transition-all overflow-hidden flex flex-col">
                    <div className="aspect-[4/3] bg-gray-100 relative overflow-hidden">
                      <img
                        src={item.image_url}
                        alt={item.title}
                        className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                      />
                      <div className="absolute top-3 right-3 bg-white/90 backdrop-blur-sm px-2 py-1 rounded-full text-xs font-bold text-gray-800 shadow-sm border border-white/50">
                        {(item.score * 100).toFixed(0)}% Match
                      </div>
                    </div>
                    <div className="p-4 flex-1 flex flex-col">
                      <div className="flex items-center gap-2 mb-2">
                        <span className="text-[10px] uppercase tracking-wider font-semibold text-indigo-600 bg-indigo-50 px-2 py-0.5 rounded-full">
                          {item.category}
                        </span>
                      </div>
                      <h3 className="font-medium text-gray-900 mb-1 line-clamp-1" title={item.title}>
                        {item.title}
                      </h3>

                      <div className="mt-auto pt-3 flex gap-1">
                        {/* Color Palette visualization */}
                        {item.color_palette && item.color_palette.slice(0, 5).map((color, idx) => (
                          <div
                            key={idx}
                            className="w-4 h-4 rounded-full border border-gray-200 shadow-sm"
                            style={{ backgroundColor: `rgb(${color[0]}, ${color[1]}, ${color[2]})` }}
                            title={`rgb(${color.join(',')})`}
                          />
                        ))}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
