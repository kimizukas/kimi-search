<div align="center">kimi-search

⚡ Fast. Async. Lightweight. YouTube Search.

A modern asynchronous Python library for searching YouTube and YouTube Music — built for speed, flexibility, and clean integration.

<p>
  <a href="https://pypi.org/project/kimi-search/"><img src="https://img.shields.io/pypi/v/kimi-search?style=for-the-badge&color=blue" alt="PyPI version"></a>
  <a href="https://pypi.org/project/kimi-search/"><img src="https://img.shields.io/pypi/pyversions/kimi-search?style=for-the-badge" alt="Python versions"></a>
  <a href="https://github.com/kimizukas/kimi-search/blob/main/LICENSE"><img src="https://img.shields.io/github/license/kimizukas/kimi-search?style=for-the-badge" alt="License"></a>
  <a href="https://github.com/kimizukas/kimi-search/stargazers"><img src="https://img.shields.io/github/stars/kimizukas/kimi-search?style=for-the-badge" alt="GitHub stars"></a>
</p><p>
  <a href="#-installation">Installation</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-features">Features</a> •
  <a href="#-documentation">Documentation</a> •
  <a href="#-license">License</a>
</p></div>---

✨ Overview

kimi-search is an async-first Python library that provides a reusable client for searching YouTube and YouTube Music.

It supports multiple search categories, automatic filter detection, concurrent queries, pagination, suggestions, and in-memory caching — all through a simple asynchronous API.

Whether you're building a music bot, media application, search utility, or automation tool, kimi-search gives you a straightforward way to retrieve YouTube search results.

🚀 Features

- ⚡ Async-first — powered by "httpx.AsyncClient".
- 🎵 YouTube Music — search songs, albums, artists, and playlists.
- 🎬 Video Search — retrieve YouTube video results.
- 📺 Channel Search — find channels and channel metadata.
- 🧠 Automatic Detection — select a suitable search filter automatically.
- 🔄 Pagination — retrieve additional results using continuation tokens.
- ⚙️ Concurrent Search — execute multiple queries efficiently.
- 🧩 Multi-Filter Search — search multiple categories for one query.
- 💡 Suggestions — retrieve YouTube search suggestions.
- 🗃️ In-Memory Caching — cache search and suggestion responses.
- 🎯 Relevance Handling — song ranking and duplicate filtering.
- 🌐 Configurable Locale — language and country preferences.
- 🔗 HTTP/2 Support — enabled when requested and available.

📦 Installation

Requirements

- Python 3.10 or newer
- Internet connection

Install from PyPI:

pip install kimi-search

The package installs its required dependencies automatically.

⚡ Quick Start

import asyncio

from kimi_search import search


async def main():
    async with search.YouTubeSearch() as youtube:
        response = await youtube.search(
            "Aruarian Dance Nujabes",
            filter="songs",
            limit=10,
        )

        for item in response["results"]:
            print(item["title"])
            print(item["url"])


if __name__ == "__main__":
    asyncio.run(main())

The async context manager automatically closes the client when the operation finishes.

🎯 Search Filters

kimi-search supports the following search filters:

Filter| Description
"all"| General YouTube search
"videos"| YouTube videos
"channels"| YouTube channels
"songs"| YouTube Music songs
"albums"| YouTube Music albums
"artists"| YouTube Music artists
"playlists"| YouTube Music playlists
"community_playlists"| Community playlists
"featured_playlists"| Featured playlists
"auto"| Automatically detect a suitable filter

Search by category

async with search.YouTubeSearch() as youtube:

    videos = await youtube.search(
        "Nujabes",
        filter="videos",
    )

    songs = await youtube.search(
        "Nujabes",
        filter="songs",
    )

    channels = await youtube.search(
        "Nujabes",
        filter="channels",
    )

🧠 Automatic Filter Detection

Use "filter="auto"" to let the library select a suitable search category based on the query.

async with search.YouTubeSearch() as youtube:
    response = await youtube.search(
        "Nujabes album",
        filter="auto",
        limit=10,
    )

You can also detect the filter independently:

from kimi_search.search import detect_filter

selected_filter = detect_filter("Nujabes album")

print(selected_filter)

"detect_filter()" returns the selected filter name.

⚙️ Client Configuration

The client accepts configurable options through its constructor.

async with search.YouTubeSearch(
    timeout=6.0,
    concurrency=10,
    cache_size=512,
    cache_ttl=300.0,
    retries=1,
    language="en",
    country="IN",
    http2=True,
) as youtube:

    response = await youtube.search("lofi hip hop")

Constructor parameters

Parameter| Default| Description
"timeout"| "6.0"| HTTP request timeout in seconds
"concurrency"| "10"| Maximum concurrent requests
"cache_size"| "512"| Maximum entries per in-memory cache
"cache_ttl"| "300.0"| Cache lifetime in seconds
"retries"| "1"| Request retry attempts
"language"| ""en""| Language preference
"country"| ""IN""| Country preference
"api_key"| "None"| Optional InnerTube API key override
"http2"| "True"| Enable HTTP/2 when supported

Performance tip: Reuse a single "YouTubeSearch" instance for multiple requests. This allows the HTTP connection pool and in-memory caches to be reused.

📚 Documentation

1. "search()"

The main search method.

response = await youtube.search(
    "Aruarian Dance Nujabes",
    filter="songs",
    limit=20,
    continuation=None,
    fallback=True,
)

Parameters

Parameter| Default| Description
"query"| Required| Search query
"filter"| ""all""| Search category
"limit"| "20"| Maximum results (1–100)
"continuation"| "None"| Token for additional results
"fallback"| "True"| Allow video fallback for empty song searches

Response structure

{
    "query": "Aruarian Dance Nujabes",
    "filter": "songs",
    "results": [],
    "continuation": None,
    "has_more": False,
    "count": 0,
    "corrected_query": None,
}

The example shows the response structure; actual values depend on the search response.

When a song search falls back to video search, the response can also contain:

{
    "fallback_from": "songs"
}

2. Result Objects

Every result is returned as a Python dictionary.

Available fields depend on the result type and the metadata supplied by YouTube.

🎬 Video results

Common fields include:

Field| Description
"type"| Result type ("video")
"source"| Result source
"id"| YouTube video ID
"title"| Video title
"url"| Video URL
"thumbnail"| Thumbnail URL
"duration"| Formatted duration
"duration_seconds"| Duration in seconds
"views"| Parsed view count
"views_text"| Original view-count text
"published"| Published-time text
"description"| Description snippet
"badges"| Video badges
"channel_name"| Channel name
"channel_id"| Channel ID
"channel_url"| Channel URL
"channel_handle"| Channel handle
"channel_verified"| Verification status
"is_live"| Live-stream indicator
"is_short"| Shorts indicator

📺 Channel results

Common fields include:

- "type"
- "id"
- "title"
- "url"
- "thumbnail"
- "handle"
- "subscribers"
- "subscribers_count"
- "video_count"
- "description"
- "badges"
- "verified"

📂 Playlist results

Common fields include:

- "type"
- "id"
- "title"
- "url"
- "thumbnail"
- "owner"
- "video_count"

🎵 Music results

Music search results provide song, artist, and album metadata when available. Their fields depend on the returned YouTube Music result type.

Important: Some fields may be "None" or unavailable. Always check the result's "type" before accessing type-specific fields.

3. Pagination

Use "next_page()" to retrieve the next page of results.

async with search.YouTubeSearch() as youtube:

    page = await youtube.search(
        "Nujabes",
        limit=10,
    )

    while page["has_more"]:

        for item in page["results"]:
            print(item.get("title"))

        page = await youtube.next_page(
            page,
            limit=10,
        )

Important: Continuation tokens are opaque. Do not manually construct or modify them.

4. Multiple Queries — "search_many()"

Search multiple queries concurrently.

async with search.YouTubeSearch(
    concurrency=10
) as youtube:

    responses = await youtube.search_many(
        [
            "Nujabes",
            "Uyama Hiroto",
            "J Dilla",
        ],
        filter="songs",
        limit=10,
    )

    for response in responses:

        if "error" in response:
            print(response["query"], response["error"])
            continue

        print(response["query"])
        print(response["count"])

The returned list preserves the input query order.

Parameters

Parameter| Default| Description
"queries"| Required| List of search queries
"filter"| ""auto""| Filter used for each query
"limit"| "20"| Maximum results per query
"concurrency"| Client setting| Concurrent search limit

Individual handled failures are returned as error dictionaries.

5. Multiple Search Categories — "search_multi()"

Search multiple filters for the same query.

async with search.YouTubeSearch() as youtube:

    response = await youtube.search_multi(
        "Nujabes",
        filters=[
            "videos",
            "songs",
            "albums",
            "artists",
        ],
        limit=5,
        concurrency=4,
    )

    for name, section in response["sections"].items():

        print(name)
        print(section.get("count", 0))

The response groups results under the "sections" dictionary.

6. Predefined Search Sections — "search_sections()"

Use "search_sections()" to search a predefined collection of categories.

async with search.YouTubeSearch() as youtube:

    response = await youtube.search_sections(
        "Nujabes",
        limit=5,
    )

    for name, section in response["sections"].items():
        print(name, section.get("count", 0))

The predefined categories are:

- Videos
- Songs
- Albums
- Artists
- Channels
- Playlists

7. Search Suggestions — "suggest()"

Retrieve YouTube search suggestions.

async with search.YouTubeSearch() as youtube:

    suggestions = await youtube.suggest(
        "nuja",
        limit=8,
    )

    for suggestion in suggestions:
        print(suggestion)

Returns a list of suggestion strings.

🛠️ Convenience Methods

For common search operations, use the dedicated methods.

Method| Search type
"search_music()"| Songs
"search_songs()"| Songs
"search_videos()"| Videos
"search_channels()"| Channels
"search_albums()"| Albums
"search_artists()"| Artists
"search_playlists()"| Playlists
"search_movies()"| Videos
"search_shorts()"| Shorts-filtered video results
"search_live()"| Live-filtered video results
"search_auto()"| Automatic filter detection
"ytsearch()"| General YouTube search

Example:

async with search.YouTubeSearch() as youtube:

    songs = await youtube.search_songs(
        "Nujabes",
        limit=10,
    )

    videos = await youtube.search_videos(
        "lofi hip hop",
        limit=10,
    )

🔥 Warm-up and Cleanup

Warm-up

Use "warmup()" to initialize the YouTube configuration before performing searches.

youtube = search.YouTubeSearch()

try:
    await youtube.warmup()

    response = await youtube.search(
        "Nujabes",
        filter="songs",
    )

finally:
    await youtube.close()

Cleanup methods

Method| Description
"close()"| Closes the HTTP client and clears in-memory state
"close_client()"| Alias for "close()"

For most applications, using the async context manager is recommended.

⚠️ Error Handling

kimi-search exposes "YouTubeSearchError" for request, response, and client-state errors.

Invalid arguments and unsupported filters raise "ValueError".

from kimi_search import search


async def find_videos(query: str):

    try:
        async with search.YouTubeSearch() as youtube:

            return await youtube.search(
                query,
                filter="videos",
            )

    except (ValueError, search.YouTubeSearchError) as exc:

        print(f"Search failed: {exc}")
        return None

"search_many()" and "search_multi()" also return error information for handled individual search failures.

💡 Best Practices

- Reuse the same client instead of creating one for every query.
- Use "async with" to handle cleanup automatically.
- Choose a specific filter when the expected result category is known.
- Use "search_many()" for independent queries.
- Use "search_multi()" when you need multiple categories for one query.
- Use "next_page()" instead of manually handling continuation tokens.
- Check result types before accessing type-specific fields.
- Handle request errors and missing metadata gracefully.

📝 Important Notes

- kimi-search is an independent, community-developed library.
- It is not affiliated with, endorsed by, or officially supported by YouTube or Google.
- The library interacts with YouTube's internal search interfaces, which may change without notice.
- Search availability and returned metadata depend on YouTube's responses, query, language, and country.
- Result fields are not guaranteed to be present for every result.
- Respect YouTube's terms, applicable laws, and content owners' rights when using returned metadata and links.

🤝 Contributing

Contributions, bug reports, and feature suggestions are welcome.

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Open a pull request.

For bugs and suggestions, use the GitHub issue tracker.

📄 License

This project is distributed under the license included in the repository.

See ""LICENSE"" (LICENSE) for details.

---

<div align="center">kimi-search

Built for developers who want a clean and asynchronous YouTube search experience.

"GitHub Repository" (https://github.com/kimizukas/kimi-search) · "PyPI Package" (https://pypi.org/project/kimi-search/) · "Report an Issue" (https://github.com/kimizukas/kimi-search/issues)

</div>