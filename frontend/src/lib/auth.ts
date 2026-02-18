import api from "./api";
import type { TokenPair, User } from "@/types";

export async function login(
  email: string,
  password: string
): Promise<TokenPair> {
  const { data } = await api.post<TokenPair>("/auth/login/", {
    email,
    password,
  });
  localStorage.setItem("access_token", data.access);
  localStorage.setItem("refresh_token", data.refresh);
  return data;
}

export async function logout(): Promise<void> {
  const refresh = localStorage.getItem("refresh_token");
  if (refresh) {
    try {
      await api.post("/auth/logout/", { refresh });
    } catch {
      // ignore — token may already be blacklisted
    }
  }
  localStorage.removeItem("access_token");
  localStorage.removeItem("refresh_token");
}

export async function getMe(): Promise<User> {
  const { data } = await api.get<User>("/auth/me/");
  return data;
}

export function isLoggedIn(): boolean {
  if (typeof window === "undefined") return false;
  return !!localStorage.getItem("access_token");
}
