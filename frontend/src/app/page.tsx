import GoogleLoginButton from '../../components/GoogleLoginButton';

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-purple-50 p-8">
      <div className="max-w-6xl mx-auto">
        <header className="text-center py-12">
          <h1 className="text-5xl font-bold text-gray-800 mb-4">
            🤖 AI Email Assistant
          </h1>
          <p className="text-xl text-gray-600">
            Your smart Gmail companion powered by AI
          </p>
        </header>
        
        <div className="bg-white rounded-2xl shadow-xl p-8 text-center">
          <h2 className="text-3xl font-semibold text-gray-800 mb-4">
            Welcome! Please login to continue
          </h2>
          {/* <button className="bg-blue-600 text-white px-8 py-3 rounded-lg font-medium hover:bg-blue-700 transition">
            Login with Google
          </button> */}
          <GoogleLoginButton />
        </div>
      </div>
    </main>
  );
}