"use client";

import { useState } from "react";
import { FcGoogle } from "react-icons/fc";

export default function GoogleLoginButton() {
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    setLoading(true);
    try {
      // First, trigger backend Google OAuth



      // const response = await fetch("http://localhost:8000/auth/google");
      // if (response.ok) {
        // This will redirect to Google login
        window.location.href = "http://localhost:8000/auth/google";
      // }



      
    } catch (error) {
      console.error("Login failed:", error);
      alert("Login failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <button
      onClick={handleLogin}
      disabled={loading}
      className="flex items-center justify-center gap-3 bg-white border border-gray-300 hover:bg-gray-50 text-gray-700 font-medium py-3 px-6 rounded-lg transition duration-200 shadow-sm w-full max-w-xs mx-auto"
    >
      <FcGoogle className="text-xl" />
      {loading ? "Redirecting..." : "Continue with Google"}
    </button>
  );
}