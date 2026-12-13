---
title: 'The Datasette JSON API'
video_id: bCYrY5N1Rzo
duration: "4:53"
---

Today, let's look at the [Datasette JSON API](https://docs.datasette.io/en/latest/json\_api.html).

Here's Datasette. This is a Datasette instance I've got up and running on my laptop. The key idea with the API is that anything you can see in Datasette can also be extracted out as JSON.

![The repos table in Datasette, with 202 rows. Above the table are a search box, filter controls, links for View and edit SQL, Export data and Columns, and a list of suggested facets.](/static/videos/day-8-json-api/frame-010.jpg)
*[0:10](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=10s) The `repos` table*

One way to do that is to add `.json` on the end of any URL, and here we get back the JSON data that we're seeing on that page.

You can also click the export data button and then click on JSON. You can copy it to your clipboard, you can copy the URL, or you can click View to see that data here.

![The Export data dialog for the repos table. It offers TSV, CSV, JSON, JSON array, Newline-delimited JSON and JSON object, each with Copy, View, Download and Copy URL actions, and an Expand labels checkbox.](/static/videos/day-8-json-api/frame-030.jpg)
*[0:30](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=30s) The Export data dialog*

You'll notice that this table has a bunch of rows on it. Each of those rows is represented as an item in the `rows` array. And a couple of those columns, the license column and the owner column, expand out into sub-objects.

![JSON for the first row, zoomed in. The owner key is an object with value 9599 and label simonw, alongside plain keys such as name, full\_name, html\_url and description.](/static/videos/day-8-json-api/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=40s) A row in the `rows` array, with `owner` expanded into an object*

That's because we have `_labels=on` in the URL here. If I take that out, they will flatten out again. That's a feature to help tap into Datasette's support for foreign key relationships between different tables.

Again, anything you can do in the UI, you can do via the API. So I can search for things like CSS, and then hit the API for this page, and I will get back just the search results for CSS. We can build a search feature on top of that API very easily.

In fact, any of the things we can do in this interface here will be reflected in the API as well. Let's facet by owner, and then let's filter to just the things owned by the Datasette organization. And we'll facet by `created_at` as well.

![The repos table filtered to the datasette owner, with two facet panels below the suggested facets: created\_at listing dates with counts, and owner showing datasette selected with a count of 33.](/static/videos/day-8-json-api/frame-090.jpg)
*[1:30](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=90s) Faceting by `owner` and `created_at`, filtered to the Datasette organization*

Now if I hit the JSON API, we can see that we've got an extra thing up here. There's a `facet_results` key with all of that facet information that we just saw, and then the regular `rows` key is showing us just the rows that match our filters.

![The JSON response zoomed in. A collapsed facet\_results key sits above the rows array, whose first row is datasette-import-table with owner label datasette.](/static/videos/day-8-json-api/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=100s) `facet_results` alongside the filtered `rows`*

So you can get a lot of stuff done just using the Datasette API from this table page. But if you want to get more advanced, you can run custom SQL as well.

Let's hit View and edit SQL. I'll format that to make it easier to see. This is the results of our query looking for things where the owner is that Datasette organization ID. I can reduce this to a shorter list of columns, run the query again, and see a smaller table.

![The SQL editor showing a query selecting a handful of columns from repos where owner equals the p0 parameter, ordered by id with limit 101. The parameter is 139249755, and the results table below has columns id, node\_id, name, full\_name, private and owner.](/static/videos/day-8-json-api/frame-130.jpg)
*[2:10](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=130s) A custom SQL query with a shorter list of columns*

Now if I hit Export data and JSON, we're getting back just the data from that SQL query. The SQL query is in the URL right there. This is effectively using SQL as an API definition language, where any read-only query that we construct in SQL, we can get those results back as JSON.

I should mention: anywhere you have `.json` you can also swap in `.csv` and get that data back in the CSV or TSV format instead.

So that's read-only data, but stuff gets even more interesting when you're authenticated and you can do operations like writing to the database. For that, Datasette has API tokens. Let's create one now.

I'm going to create an API token for my root account. I'm going to have it expire in an hour. I could create a token that can do anything I can do, but I'm going to lock it down. I'm going to say this token will only work for the `licenses` table, and it's going to let people view and insert rows but nothing else.

![A dialog titled Actions for content / licenses with 2 selected. View table and Insert rows are ticked; Delete rows, Update rows, Alter tables, Set column type, Set the label column of a table, Drop tables and Drop views are not.](/static/videos/day-8-json-api/frame-190.jpg)
*[3:10](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=190s) Restricting the token to viewing and inserting rows in `content/licenses`*

So now if I hit apply and then create token, it gives me back this token here. I can copy and paste it to my clipboard.

![The Create an API token page showing Your new token, a token starting dstok\_ with a Copy button. Below: Acts as root, Expires Never, Can View table and Insert rows in content / licenses, and a Try it out section with a curl command against /-/actor.json.](/static/videos/day-8-json-api/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=195s) The new token, with a `curl` command to try it out*

And I'll run it here. Here we're hitting the `/-/actor.json` debug endpoint, which tells me that this is a token for the root user, but it's restricted to just those `view-table` and `insert-row` permissions on `content/licenses`.

![Terminal output from curl piped to jq. The JSON has ok true and an actor with id root, token dstok, and an \_r restrictions object limiting content licenses to vt and ir.](/static/videos/day-8-json-api/frame-205.jpg)
*[3:25](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=205s) `/-/actor.json` shows the token's restrictions*

So now if I use that token and attempt to hit `content/repos.json`, I get an error, because I do not have permission to view that table using that token. If I change that to `licenses`, now I can see the licenses in that table.

![Two curl commands using the token. The first, against /content/repos.json, returns ok false with the error You do not have permission to view this table and status 403. The second, against /content/licenses.json, returns rows for Apache License 2.0 and MIT License.](/static/videos/day-8-json-api/frame-230.jpg)
*[3:50](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=230s) A 403 for `repos`, then the rows from `licenses`*

But let's insert a license. For that we can hit the `licenses/-/insert` endpoint, and we're going to feed it some JSON. We're going to feed it the list of rows that we would like to insert into that table. If I hit enter here, it says `"ok": true`.

![A curl command posting to /content/licenses/-/insert with --json and a rows list containing one object, key bsd and name BSD License. The response is ok true.](/static/videos/day-8-json-api/frame-255.jpg)
*[4:15](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=255s) Inserting a row through the API*

And then if I go back to the licenses table, we can see this new row that I've just inserted via the API.

![The licenses table in Datasette, now with 3 rows: apache-2.0, a new bsd row named BSD License, and MIT License.](/static/videos/day-8-json-api/frame-260.jpg)
*[4:20](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=260s) The new BSD License row in the table*

You'll notice that was a list of rows. You can do bulk inserts, you can do upserts, deletes. There's a wide array of operations that you can perform against these API endpoints. But you need to have an API token with permission to do the things that you're trying to do.

So that's the basics of the Datasette JSON API. Like I said, the philosophy here is anything you can do through the web app, viewing data and updating data, you need to be able to do via the API as well. And we have extensive API documentation here covering all of the other things that you can get done in this way.

![The JSON API page of the Datasette documentation, with an API stability section describing the stability promise for Datasette 1.0.](/static/videos/day-8-json-api/frame-285.jpg)
*[4:45](https://www.youtube.com/watch?v=bCYrY5N1Rzo&t=285s) The [JSON API documentation](https://docs.datasette.io/en/latest/json\_api.html)*
