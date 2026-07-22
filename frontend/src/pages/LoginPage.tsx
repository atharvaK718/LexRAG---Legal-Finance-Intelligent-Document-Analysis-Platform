import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Shield, ArrowRight, Github, Command } from 'lucide-react';
import { useAuthStore } from '@/stores/authStore';
import { Button } from '@/components/ui/Button';

export function LoginPage() {
  const [email, setEmail] = useState('demo@lexrag.com');
  const [password, setPassword] = useState('demo123');
  const [isSubmitting, setIsSubmitting] = useState(false);
  
  const login = useAuthStore(state => state.login);
  const isAuthenticated = useAuthStore(state => state.isAuthenticated);
  const navigate = useNavigate();

  useEffect(() => {
    if (isAuthenticated) {
      navigate('/workspace');
    }
  }, [isAuthenticated, navigate]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email || !password) return;
    
    setIsSubmitting(true);
    try {
      await login(email);
      navigate('/workspace');
    } catch (err) {
      console.error(err);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen w-full flex bg-black text-white font-sans selection:bg-white/20">
      
      {/* LEFT PANEL - Brand & Visuals */}
      <div className="hidden lg:flex relative w-1/2 flex-col justify-between overflow-hidden border-r border-white/10 bg-black p-12">
        
        {/* Modern Minimalist Grid Background */}
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#ffffff0a_1px,transparent_1px),linear-gradient(to_bottom,#ffffff0a_1px,transparent_1px)] bg-[size:32px_32px]" />
        
        {/* Radial Gradient Vignette for depth */}
        <div className="absolute inset-0 bg-black [mask-image:radial-gradient(ellipse_at_center,transparent_30%,black_100%)] pointer-events-none" />
        
        {/* Top Logo */}
        <div className="relative z-10 flex items-center gap-3">
          <div className="w-8 h-8 rounded bg-white flex items-center justify-center">
            <Shield className="w-5 h-5 text-black" />
          </div>
          <span className="text-xl font-semibold tracking-tight text-white">LexRAG</span>
        </div>

        {/* Center Typography */}
        <div className="relative z-10 max-w-lg mb-20">
          <div className="inline-flex items-center rounded-full border border-white/10 bg-white/5 px-3 py-1 text-sm text-gray-300 mb-6 backdrop-blur-md">
            <span className="flex h-2 w-2 rounded-full bg-blue-500 mr-2 animate-pulse"></span>
            LexRAG Enterprise v2.0
          </div>
          <h1 className="text-5xl font-bold text-white tracking-tighter leading-[1.1] mb-6">
            Institutional intelligence, <br/>
            <span className="text-gray-500">at your fingertips.</span>
          </h1>
          <p className="text-lg text-gray-400 leading-relaxed font-light">
            Securely index, search, and synthesize millions of legal and financial documents in milliseconds.
          </p>
        </div>

        {/* Bottom Testimonial/Trust */}
        <div className="relative z-10">
          <div className="flex -space-x-2 mb-4">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="w-8 h-8 rounded-full border-2 border-black bg-gray-800 flex items-center justify-center text-xs text-gray-400">
                {i}
              </div>
            ))}
          </div>
          <p className="text-sm text-gray-500">
            Trusted by top-tier law firms and investment banks.
          </p>
        </div>

      </div>

      {/* RIGHT PANEL - Login Form */}
      <div className="w-full lg:w-1/2 flex items-center justify-center p-8 relative bg-black">
        
        <div className="w-full max-w-[400px]">
          
          <div className="mb-10 text-center lg:text-left">
            <h2 className="text-3xl font-semibold tracking-tight text-white mb-2">Sign in</h2>
            <p className="text-gray-400 text-sm">Enter your details to access your workspace.</p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">
            <div className="space-y-2">
              <label className="text-xs font-medium text-gray-400 uppercase tracking-wider">Email</label>
              <input 
                type="email" 
                placeholder="name@company.com"
                className="w-full h-11 bg-transparent border border-white/10 rounded-md px-4 text-white placeholder:text-gray-600 focus:outline-none focus:border-white focus:ring-1 focus:ring-white transition-all"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>

            <div className="space-y-2">
              <div className="flex justify-between items-center">
                <label className="text-xs font-medium text-gray-400 uppercase tracking-wider">Password</label>
                <a href="#" className="text-xs text-gray-500 hover:text-white transition-colors">Forgot?</a>
              </div>
              <input 
                type="password" 
                placeholder="••••••••"
                className="w-full h-11 bg-transparent border border-white/10 rounded-md px-4 text-white placeholder:text-gray-600 focus:outline-none focus:border-white focus:ring-1 focus:ring-white transition-all"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>

            <Button 
              type="submit" 
              className="w-full h-11 bg-white text-black hover:bg-gray-200 font-medium text-sm rounded-md transition-colors mt-2"
              disabled={isSubmitting}
            >
              {isSubmitting ? (
                <div className="flex items-center justify-center gap-2">
                  <div className="w-4 h-4 border-2 border-black/20 border-t-black rounded-full animate-spin" />
                  Signing in...
                </div>
              ) : (
                <span className="flex items-center justify-center gap-2">
                  Sign in
                  <ArrowRight className="w-4 h-4" />
                </span>
              )}
            </Button>
          </form>

          <div className="mt-8 flex items-center justify-center gap-4">
            <div className="h-px bg-white/10 flex-1"></div>
            <span className="text-xs text-gray-500 uppercase tracking-widest">Or</span>
            <div className="h-px bg-white/10 flex-1"></div>
          </div>

          <div className="mt-8 grid grid-cols-2 gap-3">
            <button className="flex items-center justify-center h-11 rounded-md bg-transparent border border-white/10 hover:bg-white/5 text-gray-300 text-sm transition-colors gap-2">
              <Command className="w-4 h-4" /> SSO
            </button>
            <button className="flex items-center justify-center h-11 rounded-md bg-transparent border border-white/10 hover:bg-white/5 text-gray-300 text-sm transition-colors gap-2">
              <Github className="w-4 h-4" /> GitHub
            </button>
          </div>

          <p className="mt-12 text-center text-sm text-gray-500">
            Don't have an account? <a href="#" className="text-white hover:underline">Contact sales</a>
          </p>

        </div>
      </div>
    </div>
  );
}
