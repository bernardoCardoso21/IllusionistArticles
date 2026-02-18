import Image from "next/image";
import Link from "next/link";
import type { Article } from "@/types";

export default function ArticleCard({ article }: { article: Article }) {
  return (
    <Link href={`/articles/${article.slug}`} className="group block">
      <div className="overflow-hidden rounded-lg border border-gray-200 bg-white transition-shadow hover:shadow-md">
        {article.featured_image ? (
          <div className="relative aspect-video">
            <Image
              src={article.featured_image}
              alt={article.title}
              fill
              className="object-cover"
              sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
            />
          </div>
        ) : (
          <div className="flex aspect-video items-center justify-center bg-gray-100">
            <span className="text-4xl text-gray-300">&#9998;</span>
          </div>
        )}

        <div className="p-4">
          {article.category && (
            <span className="mb-2 inline-block text-xs font-medium uppercase tracking-wide text-blue-600">
              {article.category.name}
            </span>
          )}

          <h2 className="mb-2 text-lg font-semibold text-gray-900 group-hover:text-blue-600">
            {article.title}
          </h2>

          {article.excerpt && (
            <p className="mb-3 line-clamp-2 text-sm text-gray-600">
              {article.excerpt}
            </p>
          )}

          <div className="flex items-center gap-2 text-xs text-gray-400">
            <span>{article.author.username}</span>
            <span>&middot;</span>
            <span>
              {article.published_at
                ? new Date(article.published_at).toLocaleDateString()
                : ""}
            </span>
          </div>
        </div>
      </div>
    </Link>
  );
}
