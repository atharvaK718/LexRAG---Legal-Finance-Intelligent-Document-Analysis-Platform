import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface User {
  id: string;
  name: string;
  email: string;
  role: string;
  avatar?: string;
}

interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  login: (email: string) => Promise<void>;
  logout: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      isAuthenticated: false,
      user: null,
      
      login: async (email: string) => {
        // Simulate a network request
        await new Promise(resolve => setTimeout(resolve, 1500));
        
        set({
          isAuthenticated: true,
          user: {
            id: 'usr_12345',
            name: email.split('@')[0].replace('.', ' ').replace(/\b\w/g, l => l.toUpperCase()),
            email: email,
            role: 'Senior Counsel',
          }
        });
      },
      
      logout: () => {
        set({ isAuthenticated: false, user: null });
      }
    }),
    {
      name: 'lexrag-auth-storage',
    }
  )
);
