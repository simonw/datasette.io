#!/bin/bash
set -euf -o pipefail

# Don't output anything during this script run
exec > /dev/null

function test_path {
  if ! datasette . --get "$1"
  then
    echo "Test failed to $1" >&2
    exit 1
  fi
}

function test_path_contains {
  if ! datasette . --get "$1" | grep -F "$2"
  then
    echo "Test failed to find '$2' in $1" >&2
    exit 1
  fi
}

test_path "/"
test_path_contains "/" "Datasette Advent"
test_path_contains "/advent" "2026-day-1"
test_path_contains "/advent" 'href="/videos/day-1-csv-imports"'
test_path_contains "/videos/day-1-csv-imports" "/static/videos/day-1-csv-imports/frame-"
test_path_contains "/videos" 'href="/videos/day-1-csv-imports"'
test_path "/for"
test_path "/for/exploratory-analysis"
test_path "/plugins"
test_path "/plugins/datasette-cluster-map"
test_path "/plugins/datasette-geojson"
test_path "/tools"
test_path "/tools/shapefile-to-sqlite"
test_path "/news"
test_path "/blog"
test_path "/blog/"
test_path "/blog/2026/new-blog"
test_path "/blog/2026/new-blog/"
test_path "/-/beta"
test_path "/robots.txt"
test_path "/sitemap.xml"
test_path_contains "/sitemap.xml" "https://datasette.io/blog/2026/new-blog/"
test_path_contains "/sitemap.xml" "https://datasette.io/videos/day-1-csv-imports<"
test_path_contains "/sitemap.xml" "https://datasette.io/videos<"
test_path "/content/feed.atom"
test_path "/-/beta?q=datasette"
test_path_contains "/-/beta?q=welcome+blog" "content.db/blog_posts:/blog/2026/new-blog/"
test_path_contains "/-/beta?q=bluesky+handle" "content.db/videos:/videos/day-12-bluesky"
