import ArticleCard from "@/components/ArticleCard";
import type { Article, PaginatedResponse } from "@/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

async function getArticles(page = 1): Promise<PaginatedResponse<Article>> {
  const res = await fetch(`${API_URL}/articles/?page=${page}`, {
    next: { revalidate: 60 },
  });
  if (!res.ok) {
    return { count: 0, next: null, previous: null, results: [] };
  }
  return res.json();
}

export default async function HomePage({
  searchParams,
}: {
  searchParams: Promise<{ page?: string }>;
}) {
  const params = await searchParams;
  const page = Number(params.page) || 1;
  const data = await getArticles(page);

  return (
    <div className="mx-auto max-w-6xl px-4 py-8">
      <h1 className="mb-8 text-3xl font-bold text-gray-900">
        Latest Articles
      </h1>

      {data.results.length === 0 ? (
        <p className="text-gray-500">No articles published yet.</p>
      ) : (
        <>
          <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {data.results.map((article) => (
              <ArticleCard key={article.id} article={article} />
            ))}
          </div>

          <div className="mt-8 flex justify-center gap-4">
            {data.previous && (
              <a
                href={`/?page=${page - 1}`}
                className="rounded-md border px-4 py-2 text-sm hover:bg-gray-50"
              >
                Previous
              </a>
            )}
            {data.next && (
              <a
                href={`/?page=${page + 1}`}
                className="rounded-md border px-4 py-2 text-sm hover:bg-gray-50"
              >
                Next
              </a>
            )}
          </div>
        </>
      )}
    </div>
  );
}
