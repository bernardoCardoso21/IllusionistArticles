export interface Author {
  id: string;
  username: string;
  bio: string;
}

export interface Category {
  id: number;
  name: string;
  slug: string;
  description: string;
  parent: number | null;
}

export interface Tag {
  id: number;
  name: string;
  slug: string;
}

export type ArticleStatus =
  | "draft"
  | "in_review"
  | "published"
  | "rejected"
  | "archived";

export interface Article {
  id: string;
  title: string;
  slug: string;
  excerpt: string;
  featured_image: string | null;
  status: ArticleStatus;
  author: Author;
  category: Category | null;
  tags: Tag[];
  published_at: string | null;
  created_at: string;
}

export interface ArticleDetail extends Article {
  body_html: string;
  updated_at: string;
  meta_title: string;
  meta_description: string;
}

export interface ArticleWrite {
  title: string;
  excerpt: string;
  body_markdown: string;
  featured_image?: File | null;
  category?: number | null;
  tags?: number[];
  meta_title?: string;
  meta_description?: string;
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export interface TokenPair {
  access: string;
  refresh: string;
}

export interface User {
  id: string;
  email: string;
  username: string;
  bio: string;
  role: "admin" | "editor" | "author";
}
