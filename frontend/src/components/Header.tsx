"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { isLoggedIn, logout } from "@/lib/auth";
import { useRouter } from "next/navigation";

export default function Header() {
  const [loggedIn, setLoggedIn] = useState(false);
  const router = useRouter();

  useEffect(() => {
    setLoggedIn(isLoggedIn());
  }, []);

  const handleLogout = async () => {
    await logout();
    setLoggedIn(false);
    router.push("/");
  };

  return (
    <header className="border-b border-gray-200 bg-white">
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4">
        <Link href="/" className="text-xl font-bold text-gray-900">
          Illusionist
        </Link>

        <div className="flex items-center gap-6">
          <Link
            href="/categories"
            className="text-sm text-gray-600 hover:text-gray-900"
          >
            Categories
          </Link>
          <Link
            href="/search"
            className="text-sm text-gray-600 hover:text-gray-900"
          >
            Search
          </Link>

          {loggedIn ? (
            <>
              <Link
                href="/dashboard"
                className="text-sm text-gray-600 hover:text-gray-900"
              >
                Dashboard
              </Link>
              <button
                onClick={handleLogout}
                className="text-sm text-gray-600 hover:text-gray-900"
              >
                Logout
              </button>
            </>
          ) : (
            <Link
              href="/login"
              className="rounded-md bg-gray-900 px-4 py-2 text-sm text-white hover:bg-gray-700"
            >
              Login
            </Link>
          )}
        </div>
      </nav>
    </header>
  );
}
