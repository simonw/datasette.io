---
title: 'Datasette Edit'
video_id: gC27QLuCSAA
duration: "6:00"
---

[Datasette Edit](https://edit.datasette.io/) is a free website that lets you create, edit, and clean SQLite databases entirely in your browser. You can open files in Datasette Edit, manipulate them, export them as SQLite, and at no point does any of your data leave your own computer.

![The Datasette Edit homepage at edit.datasette.io. "Create, edit and clean SQLite databases directly in your browser. Open an existing database, import CSV, TSV or JSON files, or start from scratch." Below is a drop area for CSV, TSV or JSON files, an "Open SQLite database" button and a "Start with an empty database" link.](/static/videos/day-23-datasette-edit/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=gC27QLuCSAA&t=5s) The Datasette Edit homepage*

Let's try a demo. Here is a CSV file of pelican observations from [iNaturalist](https://www.inaturalist.org/). I'm going to pull this in. I'm going to import it into a table. Call it `observations`. Give it a primary key of `id`.

![A "Create a table in data" dialog with the table name set to observations and the primary key set to id. It is previewing the first 100 rows of a 13.1 MB file, with detected column types for id, uuid, observed\_on\_string and observed\_on, and a "Create table" button.](/static/videos/day-23-datasette-edit/frame-025.jpg)
*[0:25](https://www.youtube.com/watch?v=gC27QLuCSAA&t=25s) Importing the CSV into a table*

This all looks good to me. I'll click import here. It loads all of this data in, and it will give me this as a full Datasette explorable interface in my browser.

![The dialog showing a progress bar: "19,893 rows imported, 76% of 13.1 MB..." with a "Stop import" button.](/static/videos/day-23-datasette-edit/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=gC27QLuCSAA&t=35s) The import in progress*

This is running entirely with WebAssembly and [Pyodide](https://pyodide.org/), so nothing here has been uploaded to a server. It's all running locally. And I've got 26,000 sightings in here.

![The observations table page in Datasette, running inside Datasette Edit. A banner reads "Your database is private. Changes are saved locally in this browser." The table has 10,000+ rows, filter controls and suggested facets including quality\_grade, license, scientific\_name, common\_name and taxon\_id.](/static/videos/day-23-datasette-edit/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=gC27QLuCSAA&t=40s) The imported observations table*

And I could export this as a SQLite database right now, but I'm going to make some manipulations to it instead. I'm going to clean up this data a little bit.

Let's start by cleaning up the species information here. We've got a whole bunch of duplicate data here across these different columns.

![The table scrolled sideways to the species\_guess, scientific\_name, common\_name, iconic\_taxon\_name and taxon\_id columns. Row after row repeats Brown Pelican, Pelecanus occidentalis, Brown Pelican, Aves, 4328.](/static/videos/day-23-datasette-edit/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=gC27QLuCSAA&t=65s) Duplicate species data in every row*

So what we can do is we can click on "Extract this column". We're actually going to extract the taxon ID, the taxon name, the common name and the scientific name. We'll use `species` as the table, and the primary key is going to be that taxon ID, which we'll just call `species_id` here. And let's rename it to `id` in this table. So we'll have `id`, `scientific_name`, `common_name` and `iconic_taxon_name`. And it's already telling us six rows in this new species table.

![The "Extract columns" dialog for observations. Checked columns include common\_name, iconic\_taxon\_name and taxon\_id, which is renamed to id. The new table name is species, the primary key is id and the foreign key column is species\_id. A diagram shows observations gaining a species\_id column pointing at species.id, with 26,113 rows in observations and 6 rows in species. The button reads "Extract 4 columns".](/static/videos/day-23-datasette-edit/frame-092.jpg)
*[1:32](https://www.youtube.com/watch?v=gC27QLuCSAA&t=92s) Extracting four columns into a species table*

This all looks good. I'll click that button.

![A confirmation with a green tick: "Created species with 6 rows. observations.species\_id now points at species.id", with "View species" and "Done" buttons.](/static/videos/day-23-datasette-edit/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=gC27QLuCSAA&t=100s) The species table has been created*

And we've now refactored that out into this new table here, where for each of these, say, my favorite pelican, the California Brown Pelican, I can go through and see all of those observations.

![The species table with six rows: Brown Pelican, Galápagos Brown Pelican, Eastern Brown Pelican, California Brown Pelican, West Indian Brown Pelican and Tropical Pacific Brown Pelican, each with its scientific name, Aves, and links to the observations that reference it. California Brown Pelican has 1,583 total.](/static/videos/day-23-datasette-edit/frame-105.jpg)
*[1:45](https://www.youtube.com/watch?v=gC27QLuCSAA&t=105s) The six rows of the species table*

So we're performing some manipulations on this data just to clean it up and make the database a little bit nicer to work with.

Let's do the same thing for this `user_id`, `user_login`, `user_name`. Extract that.

![The observations table with the menu for the user\_id column open. Its items are Sort ascending, Sort descending, Facet by this, Column statistics, Set custom type, Extract this column and Hide this column.](/static/videos/day-23-datasette-edit/frame-120.jpg)
*[2:00](https://www.youtube.com/watch?v=gC27QLuCSAA&t=120s) "Extract this column" in the column menu*

New table's going to be called `users`. We'll give it a `user_id`, `user_login`, `user_name`. So `user_id` will become `id`. We'll have `user_login` and `user_name`. That all looks good. Let's set the `user_login` as that label column.

![The "Extract columns" dialog with the new table name users, primary key id, foreign key column user\_id and the label column set to user\_login. The preview shows 26,113 rows in observations and 11,733 rows in users. The button reads "Extract 3 columns".](/static/videos/day-23-datasette-edit/frame-135.jpg)
*[2:15](https://www.youtube.com/watch?v=gC27QLuCSAA&t=135s) Extracting the user columns, with user\_login as the label*

We've done that. Now we've got a users table that links through to our observations.

![The users table with id, user\_login and user\_name columns, and a column of links to each user's observations, labelled with the species name such as Pelecanus occidentalis.](/static/videos/day-23-datasette-edit/frame-140.jpg)
*[2:20](https://www.youtube.com/watch?v=gC27QLuCSAA&t=140s) The users table, linking to observations*

So this is some relatively straightforward refactoring that we've done. We've already split this table up into three separate tables. It's looking a lot more like a normalized database.

![The database page listing three tables. observations has more than 10,000 rows and links to species and users. species has 6 rows and users has more than 10,000 rows, and both link to observations.](/static/videos/day-23-datasette-edit/frame-145.jpg)
*[2:25](https://www.youtube.com/watch?v=gC27QLuCSAA&t=145s) Three tables: observations, species and users*

So we've now got this observations table. Wouldn't it be nice if we could use AI to start interacting with our data? Datasette has a plugin called [Datasette Agent](https://github.com/datasette/datasette-agent), which adds an AI assistant to Datasette. And the Datasette Edit website can do that against your own [OpenRouter](https://openrouter.ai/) account. OpenRouter is a service that provides access to models from dozens of different providers all in one place.

![The Datasette Agent page in Datasette Edit. "Chat with an AI model about your databases, using your own OpenRouter account. Your messages and any data the agent reads, including table schemas and query results, are sent to OpenRouter and the provider of the model you choose." Below a "Connect OpenRouter" button it explains that OpenRouter bills you for what you use, and that signing in creates a key with a suggested $5 limit and one-day expiry that you can change.](/static/videos/day-23-datasette-edit/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=gC27QLuCSAA&t=165s) Datasette Agent asks to connect to OpenRouter*

I'm going to connect to my existing OpenRouter account here. And now OpenRouter is checking that I want to give Datasette Edit access to my API key, and I can set a credit limit. I can say, "Only allowed to spend up to $3 and it will expire in one day." I click "Authorize". It sends me back.

![An OpenRouter "Authorize" window. The credit limit is set to 3. A warning says "Authorizing this request will allow an external app to create an API key. The app will be able to use your credits and make requests on your behalf. Make sure you recognize this URL before proceeding", followed by https://edit.datasette.io/openrouter.html, with Deny and Authorize buttons.](/static/videos/day-23-datasette-edit/frame-188.jpg)
*[3:08](https://www.youtube.com/watch?v=gC27QLuCSAA&t=188s) Authorizing a key with a $3 credit limit*

And now I have the ability to query my data with Datasette Agent. Tell me about the observations table.

![The Datasette Agent page with a box reading "Ask a question about your data... (# to tag a table or query)", a Model menu showing an OpenRouter model and a "Start chat" button.](/static/videos/day-23-datasette-edit/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=gC27QLuCSAA&t=195s) Datasette Agent, ready for a question*

So here we go. This is now running queries using tool calls from the agent against that SQLite database that's running in my browser and figuring out interesting things. It's counted the number of records. It's figured out the time period that they span, counted the number of users and the number of species. This is a nice sort of starting point.

![A chat with the agent. Its answer says observations contains 26,113 records, each with a unique id, spanning 2026-01-01 through 2026-12-01 and covering 11,733 users and 6 species. Most observations are marked research (25,666) and 447 are needs\_id. It has 35 columns.](/static/videos/day-23-datasette-edit/frame-210.jpg)
*[3:30](https://www.youtube.com/watch?v=gC27QLuCSAA&t=210s) The agent describes the observations table*

Tell me about the columns with few values. And we're in data cleaning mode, so let's see if there are any other opportunities for us to clean things up a little bit.

That's interesting. If we look at the `quality_grade`, we've got 25,000 research grade observations and then 447 observations that have a grade of `needs_id`.

![A table of results from the agent listing columns, values and counts. quality\_grade has research at 25666 and needs\_id at 447. Below are counts for each species\_id.](/static/videos/day-23-datasette-edit/frame-235.jpg)
*[3:55](https://www.youtube.com/watch?v=gC27QLuCSAA&t=235s) Counts for the columns with few values*

Show me the `needs_id` records. I can view that SQL query and it's found 447 records that it classifies as `needs_id`.

![The agent's results table, followed by the text "Here are the 447 needs\_id records, with observation date, species guess and ID, user ID, identification counts, and record URL. They're sorted newest first." A "View SQL query" link sits below the table.](/static/videos/day-23-datasette-edit/frame-255.jpg)
*[4:15](https://www.youtube.com/watch?v=gC27QLuCSAA&t=255s) The 447 needs\_id records*

Now, in iNaturalist terms, that means that somebody uploaded a photograph of a pelican, said what they thought it was, but no other iNaturalist user has come in to confirm that their sighting looks legit.

You know what? Let's delete those entirely. We could say, "Delete them." And Datasette Agent figures out that it should run `DELETE FROM observations WHERE quality_grade = 'needs_id'`

![A yellow confirmation panel in the chat. A table shows the operations delete and read on the observations table in the data database, needing the delete-row and view-table permissions. Below: "Execute 1 write SQL statement against database 'data'?" with Yes and No buttons.](/static/videos/day-23-datasette-edit/frame-270.jpg)
*[4:30](https://www.youtube.com/watch?v=gC27QLuCSAA&t=270s) The agent asks before running the delete*

I'll click yes on that. It's deleted those 447 rows.

![The chat after clicking Yes: "Executed 1 write SQL statement against data. Query executed, 447 rows affected".](/static/videos/day-23-datasette-edit/frame-275.jpg)
*[4:35](https://www.youtube.com/watch?v=gC27QLuCSAA&t=275s) 447 rows deleted*

And now if we go back to our observations table, we can see that `quality_grade` is exclusively research now. So again, a little data cleaning operation that we've carried out there.

![The observations table faceted by quality\_grade. The facet shows a single value, research, with 25,666 rows.](/static/videos/day-23-datasette-edit/frame-285.jpg)
*[4:45](https://www.youtube.com/watch?v=gC27QLuCSAA&t=285s) Only research grade observations remain*

I'm going to do a tiny bit more. These two columns here, the `uuid` and `observed_on_string`, don't look very interesting. So I'm going to "Alter table" and I'm going to drop both of those columns. It says, yep, it's going to drop those. Apply changes.

![The "Alter table observations" dialog on its "Review changes" step. A warning reads "Warning: data in dropped columns will be permanently lost." The changes listed are "Drop column uuid" and "Drop column observed\_on\_string". The button reads "Applying...".](/static/videos/day-23-datasette-edit/frame-304.jpg)
*[5:04](https://www.youtube.com/watch?v=gC27QLuCSAA&t=304s) Reviewing the two dropped columns*

And now that table's just a little bit tidier.

![The observations table now starting with the columns id, observed\_on, time\_observed\_at, time\_zone and user\_id. The user\_id column shows each user's login as a link.](/static/videos/day-23-datasette-edit/frame-308.jpg)
*[5:08](https://www.youtube.com/watch?v=gC27QLuCSAA&t=308s) The tidier observations table*

So now we can export our work. If we scroll down to the bottom and click "Export SQLite", it'll download a database called `data.db`. It's 10.8 megabytes.

![The bottom of the page, with "Open SQLite database" and "Export SQLite" links in the footer. The browser's downloads list is open at the top with data.db as the newest download.](/static/videos/day-23-datasette-edit/frame-315.jpg)
*[5:15](https://www.youtube.com/watch?v=gC27QLuCSAA&t=315s) Exporting the database as a SQLite file*

And that means if our browser data expires, or if we want to open this on another computer, we've got that backup of everything that we've done here. It's also ready for us to share with other people.

And just to demonstrate that, I'm going to drop our observations table here.

![The data database page with a banner reading "Table observations dropped". The database now has 2 tables.](/static/videos/day-23-datasette-edit/frame-330.jpg)
*[5:30](https://www.youtube.com/watch?v=gC27QLuCSAA&t=330s) The observations table dropped*

I'm going to click "Open SQLite database". And I'm going to reopen that database here, which gets renamed to `data_2`, and there's our data opened again in Datasette Edit.

![A database page titled data\_2 with 3 tables, 11.3 MB. The observations table is listed again with more than 10,000 rows and links to species and users.](/static/videos/day-23-datasette-edit/frame-345.jpg)
*[5:45](https://www.youtube.com/watch?v=gC27QLuCSAA&t=345s) The exported file reopened as data\_2*

So that's Datasette Edit. It's a free tool that anyone can use to import data, clean it up, manipulate it, then export it back out as a SQLite database ready to share with other people. And it has integration with Datasette Agent, so you can use AI to explore and help clean your data as well.
