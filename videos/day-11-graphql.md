---
title: 'Adding GraphQL support to Datasette, and assembling queries with Datasette Agent'
video_id: 3t8vW4eu6eM
duration: "4:14"
---

[datasette-graphql](https://github.com/simonw/datasette-graphql) is a plugin for [Datasette](https://datasette.io/) that adds GraphQL APIs directly against your existing SQLite databases. So let's dive in and take a look at what it can do.

![The datasette-graphql repository on GitHub. The README describes it as a Datasette plugin providing an automatic GraphQL API for your SQLite databases, with links to a blog post and a live demo in Datasette Lite.](/static/videos/day-11-graphql/frame-000.jpg)
*[0:00](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=0s) The [datasette-graphql](https://github.com/simonw/datasette-graphql) README on GitHub*

Here is my database of [iNaturalist](https://www.inaturalist.org/) pelican observations in 2026. I can click through and see one of those tables. And with the plugin installed, I get this new option up here to hit a GraphQL API for observations.

![The observations table in a Datasette database called pelicans. The Table actions menu is open with three items: Alter table, Set label column and GraphQL API for observations, described as "Open example query for this table in GraphiQL".](/static/videos/day-11-graphql/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=20s) The new table action added by the plugin*

And I can run that query straight away and get back the results.

![The GraphiQL interface. On the left is a query asking for observations with totalCount, pageInfo and nodes listing every column of the table. On the right is the JSON response, with a totalCount of 10001 and the first observation, from Carolina Beach, NC.](/static/videos/day-11-graphql/frame-025.jpg)
*[0:25](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=25s) The example query for the table, run in GraphiQL*

Now, if we look at this query, you'll see that we're asking for observation records. And for each one we ask for all of these different fields. And then down here, for the `user_id` we have nested fields. We're saying for each user we want to get the `id` and the `user_login`. And for each species, we want the `id` and the `common_name`.

![The end of the GraphiQL query, where user\_id is followed by a nested block asking for id and user\_login, and species\_id by a block asking for id and common\_name. The response shows user\_login "mike\_cove" and common\_name "Brown Pelican" for the first observation.](/static/videos/day-11-graphql/frame-045.jpg)
*[0:45](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=45s) Nested fields for the `user_id` and `species_id` foreign keys*

This is the magic of GraphQL because this is following foreign key relationships in Datasette, and I can hit Control-Space to bring up an autocomplete for other available fields. I'm going to add `common_name`, `scientific_name`, and `iconic_taxon_name`. If I do that, I get back the Brown Pelican, Pelecanus occidentalis, and Aves as the taxon name. This is pretty cool.

![The species\_id block of the query now asks for id, common\_name, scientific\_name and iconic\_taxon\_name. The response for the first observation shows "Brown Pelican", "Pelecanus occidentalis" and "Aves".](/static/videos/day-11-graphql/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=65s) Two more species fields added to the query*

This also works for nesting. I can say, give me back the first three observations of this creature. And for each one of those, let's go for the time, the `time_observed_at`. And now I'm getting back current observations. And then for each species, I get back other times of observations as well.

![Inside the species\_id block the query now includes observations\_list(first:3) with nodes asking for time\_observed\_at. The response shows an observations\_list for the Brown Pelican holding three time\_observed\_at values, all on January 1st 2026.](/static/videos/day-11-graphql/frame-090.jpg)
*[1:30](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=90s) `observations_list(first:3)` nested inside the species*

We can nest things quite deeply here to pull back information on top of information. This is the magic of GraphQL. It's a way of gathering data across many different database tables, all in a single go.

So this works great if you already know GraphQL. If you don't know GraphQL, I've added a feature to this plugin which lets [Datasette Agent](https://agent.datasette.io/) help you out with it. So let's switch to Datasette Agent and I'm going to say "tell me about the—" I can actually type `#` and autocomplete against a table. "Tell me about the observations table."

![The Datasette Agent start page. The prompt box reads "tell me about the #observations" with a green TABLE observations tag above it. Below the box it says Model: gpt-6.3-astra, next to a Start chat button.](/static/videos/day-11-graphql/frame-117.jpg)
*[1:57](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=117s) Tagging the observations table with `#` in Datasette Agent*

And this is going to do the normal Datasette Agent thing. I'm running against the new GPT-6.3 Astra at the moment. Runs a few queries and it tells me about that.

Now I'll say, "construct a GraphQL query to get the 10 most recent sightings of the California Brown Pelican." So this is where the new plugin comes in. You can see we've got new tools. We've got a `graphql_schema` tool that shows it the schema, and it can run GraphQL queries and it can also pop open this panel here with the query that it ran.

![The chat on the left explains the query: first: 10 limits the results, sort\_desc: time\_observed\_at sorts newest first, and where matches all species IDs associated with the California Brown Pelican subspecies. On the right a GraphiQL panel shows a query called LatestCaliforniaBrownPelicans with a where argument starting "species\_id IN (S", and results from Umatilla County, OR and Oakland, CA.](/static/videos/day-11-graphql/frame-150.jpg)
*[2:30](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=150s) The agent's GraphQL query, opened in a GraphiQL panel beside the chat*

So we asked for the last 10 sightings of the California Brown Pelican. That's interesting. It chose to solve that by adding a `where` clause. This is a feature of the GraphQL extension where you can add little fragments of SQL. I'm going to say, "do that without the where clause."

And hopefully what it'll do now is it'll look up the ID of the California Brown Pelican. It's done that, and then it will construct a new GraphQL query, which this time filters for where the species ID is one of 3, 24, 31, 35, 44, and 62.

![The chat shows a query called CaliforniaBrownPelicanIDs that the agent used to look up species by common\_name, and says the in operator then matches observations against all six IDs. The GraphiQL panel is scrolled sideways to the end of the filter line, which reads \[3, 24, 31, 35, 44, 62\].](/static/videos/day-11-graphql/frame-182.jpg)
*[3:02](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=182s) The rewritten query filters on six species IDs*

What are those species IDs? This is entirely my fault. It turns out when I constructed this database, I did actually create multiple versions of the California brown pelican. Let's go and confirm that for ourselves. If we look in the species table, here we go, look, there are 68 rows, and of those 68, six of them are indeed the California Brown Pelican.

![The species table in Datasette, filtered by a facet to scientific\_name "Pelecanus occidentalis californicus", which has 6 rows. Rows 3, 24, 31 and 35 are visible, with species\_guess values of California Brown Pelican, Pelecanus occidentalis californicus, Brown Pelican and Pelícano Californiano. All have the common\_name California Brown Pelican and taxon\_id 123829.](/static/videos/day-11-graphql/frame-207.jpg)
*[3:27](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=207s) Six rows in the species table for the same subspecies*

This is my fault. When I created this database, I didn't sufficiently normalize it. That's kind of cool that it not only spotted that for me, but it came up with this quite creative workaround.

![The chat, with the question "what are those species IDs?" followed by a sql\_query tool call and a table of id and species\_guess: 3 California Brown Pelican, 24 Pelecanus occidentalis californicus, 31 Brown Pelican, 35 Pelícano Californiano, 44 with a blank name, and Californische bruine pelikaan. The GraphiQL panel shows the query using filter: {species\_id: {in: ...](/static/videos/day-11-graphql/frame-220.jpg)
*[3:40](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=220s) The agent's answer to "what are those species IDs?"*

So I'll show you one more thing that you can do with this. Every time it runs a GraphQL query, you get this button here, this "Copy as cURL" button.

![The chat scrolled to the GraphQL tool calls. Under the results table are two small buttons, Open in GraphiQL and one that now reads Copied. Under the graphql\_show\_in\_panel call are Opened in GraphiQL and Copy as cURL. Below, the agent says "Here's the same query using native GraphQL filtering, without a where clause or embedded SQL".](/static/videos/day-11-graphql/frame-226.jpg)
*[3:46](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=226s) "Open in GraphiQL" and "Copy as cURL" buttons under each GraphQL tool call*

And if I click that and switch to a terminal, I can paste that in.

![A terminal with the pasted command: curl 'http://127.0.0.1:3345/graphql/pelicans' -H 'Content-Type: application/json' --data-raw with a JSON body holding the LatestCaliforniaBrownPelicans query, first: 10, sort\_desc: time\_observed\_at, filter: {species\_id: {in: \[3, 24, 31, 35, 44, 62\]}}.](/static/videos/day-11-graphql/frame-229.jpg)
*[3:49](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=229s) The copied `curl` command pasted into a terminal*

And I will get back the exact results that I just saw. If I pipe through [jq](https://jqlang.org/), I can pretty-print them.

![The terminal showing the end of the indented JSON output: three observations with time\_observed\_at, place\_guess and url values, from Fernan Lake Village, ID and McKinleyville, CA on November 29th 2026.](/static/videos/day-11-graphql/frame-236.jpg)
*[3:56](https://www.youtube.com/watch?v=3t8vW4eu6eM&t=236s) The same results, pretty-printed by `jq`*

So you can see that we can use Datasette Agent to help us construct GraphQL queries, and then we can copy those out and use those from the API client of our choice.

If you want to try this out yourself, you can install Datasette, install `datasette-graphql`, and then add the `datasette-agent` plugin as well, and you'll be able to do everything that I've demonstrated in this video.
