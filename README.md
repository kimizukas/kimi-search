kimi-search

""PyPI version" (https://img.shields.io/pypi/v/kimi-search?color=blue)" (https://pypi.org/project/kimi-search/)
""Python versions" (https://img.shields.io/pypi/pyversions/kimi-search)" (https://pypi.org/project/kimi-search/)
""License" (https://img.shields.io/github/license/kimizukas/kimi-search)" (LICENSE)
""GitHub stars" (https://img.shields.io/github/stars/kimizukas/kimi-search?style=flat)" (https://github.com/kimizukas/kimi-search)

An asynchronous Python library for searching YouTube and YouTube Music.

"kimi-search" provides a reusable async client for searching videos, channels, songs, albums, artists, and playlists. It includes automatic filter detection, in-memory caching, concurrent searches, suggestions, and continuation-based pagination.

Features

- Async-first API powered by "httpx".
- YouTube and YouTube Music search.
- Search videos, channels, songs, albums, artists, and playlists.
- Automatic search filter detection.
- Concurrent multi-query searching.
- Multi-filter search for a single query.
- YouTube search suggestions.
- Continuation-based pagination.
- In-memory result and suggestion caching.
- Duplicate filtering and song relevance ranking.
- Configurable timeout, concurrency, retries, language, and country.
- HTTP/2 support when enabled and available.

Installation

Requires Python 3.10 or newer.

pip install kimi-search

Quick Start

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

Search Filters

Filter| Description
"all"| General YouTube search
"videos"| Videos
"channels"| Channels
"songs"| Songs on YouTube Music
"albums"| Albums on YouTube Music
"artists"| Artists on YouTube Music
"playlists"| Playlists on YouTube Music
"community_playlists"| Community playlists
"featured_playlists"| Featured playlists
"auto"| Automatically detects a suitable filter

async with search.YouTubeSearch() as youtube:
    videos = await youtube.search("Nujabes", filter="videos")
    songs = await youtube.search("Nujabes", filter="songs")
    channels = await youtube.search("Nujabes", filter="channels")

Automatic Filter Detection

async with search.YouTubeSearch() as youtube:
    response = await youtube.search(
        "Nujabes album",
        filter="auto",
    )

You can also use "detect_filter()" independently:

from kimi_search.search import detect_filter

selected_filter = detect_filter("Nujabes album")

print(selected_filter)
# albums

Client Configuration

All constructor arguments are keyword-only.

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

Parameter| Default| Description
"timeout"| "6.0"| HTTP timeout in seconds
"concurrency"| "10"| Maximum concurrent requests
"cache_size"| "512"| Maximum entries per in-memory cache
"cache_ttl"| "300.0"| Search cache lifetime in seconds
"retries"| "1"| Retry attempts
"language"| ""en""| Language preference
"country"| ""IN""| Country code
"api_key"| "None"| Optional InnerTube API key override
"http2"| "True"| Enable HTTP/2 when supported

Tip: Reuse one client for multiple searches. Creating a new client for every query prevents efficient reuse of its HTTP connection pool and cache.

API Reference

"search()"

await youtube.search(
    query,
    filter="all",
    limit=20,
    continuation=None,
    fallback=True,
)

Returns a dictionary containing:

Key| Description
"query"| Normalized search query
"filter"| Filter used
"results"| List of result dictionaries
"continuation"| Token for the next page, or "None"
"has_more"| Whether more results are available
"count"| Number of returned results
"corrected_query"| Corrected query, if provided by YouTube

"limit" must be between 1 and 100.

For song searches, "fallback=True" allows video search if no song results are returned.

Result Objects

Each result is a dictionary. Available fields depend on the result's "type".

Video results can include:

- "type", "source", "id"
- "title", "url", "thumbnail"
- "duration", "duration_seconds"
- "views", "views_text", "published"
- "description", "badges"
- "channel_name", "channel_id", "channel_url"
- "channel_handle", "channel_verified"
- "is_live", "is_short"

Channel results can include:

- "title", "id", "url", "thumbnail"
- "handle", "subscribers", "subscribers_count"
- "video_count", "description", "verified"

Playlist results can include:

- "title", "id", "url", "thumbnail"
- "owner", "video_count"

Music results provide song, artist, and album metadata when available.

Some fields can be "None" or unavailable. Always check the result's "type" before accessing type-specific fields.

Pagination

Use "next_page()" with the previous response.

async with search.YouTubeSearch() as youtube:
    page = await youtube.search("Nujabes", limit=10)

    while page["has_more"]:
        for item in page["results"]:
            print(item.get("title"))

        page = await youtube.next_page(page, limit=10)

Continuation tokens are opaque. Do not construct or modify them manually.

Multiple Queries

"search_many()" searches multiple queries concurrently and preserves their input order.

async with search.YouTubeSearch(concurrency=10) as youtube:
    responses = await youtube.search_many(
        ["Nujabes", "Uyama Hiroto", "J Dilla"],
        filter="songs",
        limit=10,
    )

    for response in responses:
        if "error" in response:
            print(response["query"], response["error"])
            continue

        print(response["query"], response["count"])

Multiple Search Sections

"search_multi()" searches multiple filters for the same query.

async with search.YouTubeSearch() as youtube:
    response = await youtube.search_multi(
        "Nujabes",
        filters=["videos", "songs", "albums", "artists"],
        limit=5,
        concurrency=4,
    )

    for name, section in response["sections"].items():
        print(name, section.get("count", 0))

For predefined search sections, use "search_sections()":

async with search.YouTubeSearch() as youtube:
    response = await youtube.search_sections("Nujabes", limit=5)

Search Suggestions

async with search.YouTubeSearch() as youtube:
    suggestions = await youtube.suggest("nuja", limit=8)

    for suggestion in suggestions:
        print(suggestion)

Convenience Methods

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
"ytsearch()"| General search

These methods accept a "limit" keyword argument.

Warm-up and Cleanup

Use "warmup()" to initialize the YouTube configuration before searching.

youtube = search.YouTubeSearch()

try:
    await youtube.warmup()

    response = await youtube.search(
        "Nujabes",
        filter="songs",
    )
finally:
    await youtube.close()

The client also provides:

- "close()" — closes the HTTP client and clears in-memory state.
- "close_client()" — alias for "close()".

For normal usage, the async context manager is recommended.

Error Handling

The library exposes "YouTubeSearchError" for request, response, and client-state errors.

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

"search_many()" and "search_multi()" return error information for handled individual search failures.

Notes

- This is an independent library, not an official YouTube or Google product.
- YouTube may change its internal endpoints or website behavior without notice.
- Search availability and metadata depend on YouTube's response, query, language, and country.
- Result fields are not guaranteed to be present for every result.
- Respect YouTube's terms, applicable laws, and content owners' rights when using returned metadata and links.

License

See "LICENSE" (LICENSE).