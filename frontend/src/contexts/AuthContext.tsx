import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import { api, ApiError, ensureCsrf } from "../lib/api";
import type { Me } from "../lib/types";

interface AuthState {
  me: Me | null;
  loading: boolean;
  login: (username: string, password: string) => Promise<Me>;
  logout: () => Promise<void>;
  refresh: () => Promise<void>;
  hasPermission: (key: string) => boolean;
  hasAnyPermission: (keys: string[]) => boolean;
}

const AuthContext = createContext<AuthState | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [me, setMe] = useState<Me | null>(null);
  const [loading, setLoading] = useState(true);

  const refresh = useCallback(async () => {
    try {
      const current = await api.me();
      setMe(current);
    } catch (error) {
      if (!(error instanceof ApiError) || error.status !== 401) {
        // Keep the session but surface nothing here; screens handle their own errors.
      }
      setMe(null);
    }
  }, []);

  useEffect(() => {
    let active = true;
    (async () => {
      await ensureCsrf();
      if (active) {
        await refresh();
        setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, [refresh]);

  const login = useCallback(async (username: string, password: string) => {
    const current = await api.login(username, password);
    setMe(current);
    return current;
  }, []);

  const logout = useCallback(async () => {
    try {
      await api.logout();
    } finally {
      setMe(null);
    }
  }, []);

  const hasPermission = useCallback(
    (key: string) => Boolean(me?.permissions.includes(key)),
    [me],
  );

  const hasAnyPermission = useCallback(
    (keys: string[]) => keys.some((key) => Boolean(me?.permissions.includes(key))),
    [me],
  );

  const value = useMemo<AuthState>(
    () => ({ me, loading, login, logout, refresh, hasPermission, hasAnyPermission }),
    [me, loading, login, logout, refresh, hasPermission, hasAnyPermission],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthState {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
}
