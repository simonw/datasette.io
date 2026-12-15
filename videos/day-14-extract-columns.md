---
title: 'Refactoring tables in Datasette with "extract columns"'
video_id: Dp9qQLwf_u8
duration: "4:42"
---

I'm going to preview a feature that's due out in the next [Datasette](https://datasette.io/) release, any day now, which helps you clean up data in a large table. Here's a table of 26,000 pelican observations that I exported from [iNaturalist](https://www.inaturalist.org/) originally as a CSV file, and you can see that some of the columns in here are a bit duplicative.

![The observations table in a database called pelicans, in Datasette, showing 26,113 rows. Below the filter controls is a long list of suggested facets including quality\_grade, license, species\_guess, scientific\_name, common\_name and taxon\_id.](/static/videos/day-14-extract-columns/frame-010.jpg)
*[0:10](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=10s) The `observations` table: 26,113 rows*

Like we've got a user ID, a user login, and a user name. These are all the same concepts. So you will always see the same triple of values whenever a particular user did something.

![The same table scrolled sideways to the user\_id, user\_login and user\_name columns. Each row has a numeric ID and a login, and some also have a full name.](/static/videos/day-14-extract-columns/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=20s) Three columns that describe the same user*

We've got things like the license, which is a string right there. We've got species information towards the end, which is split again into the scientific name and the common name and the taxon ID. This data's a little bit of a mess. And so this new feature called [extract columns](https://github.com/simonw/datasette/pull/3225) helps us tidy that up.

![The table scrolled further right to species\_guess, scientific\_name, common\_name, iconic\_taxon\_name and taxon\_id. Almost every visible row reads Brown Pelican, Pelecanus occidentalis, Brown Pelican, Aves, 4328.](/static/videos/day-14-extract-columns/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=40s) The species columns repeat the same values on every row*

Let's start with the simplest example. We've got this column full of licenses. These are strings. I can click on here and click extract this column.

![The column actions menu for the license column, a TEXT column with values such as CC0 and CC-BY-NC. The menu lists Sort ascending, Sort descending, Facet by this, Column statistics, Set custom type, Extract this column, Hide this column and Show not-blank rows.](/static/videos/day-14-extract-columns/frame-050.jpg)
*[0:50](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=50s) The column menu has a new "Extract this column" option*

And I'm going to create a new table called `licenses`. I'm going to give it a `license_id` foreign key. And it gives me a little preview saying, okay, this is what we're going to do. We're going to create a new licenses table with that license in, and it'll have values that look like this.

![The Extract columns dialog for the observations table. The new table name is licenses, the primary key is "Generate id" and the foreign key column is license\_id. The preview says 26,113 rows in observations and 8 rows in licenses, and lists the most common values: CC-BY-NC 18,160, empty string 4,446, CC-BY 1,935, CC0 886, CC-BY-NC-ND 361, CC-BY-NC-SA 310, and 2 others.](/static/videos/day-14-extract-columns/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=65s) The Extract columns dialog previews the result*

So I click extract column. It says it created licenses with eight rows. And here they are. This is a new column. It's a many-to-one relationship column with all of these licenses in.

![The new licenses table with id and license columns and eight rows: CC0, CC-BY-NC, a blank value, CC-BY, CC-BY-NC-ND, CC-BY-NC-SA, CC-BY-ND and CC-BY-SA.](/static/videos/day-14-extract-columns/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=75s) The new `licenses` table*

And if I go through to say Creative Commons BY-NC, you can see that this is tagged by over 10,000 observations here.

![The row page for licenses: 2, CC-BY-NC. A Related rows section says observations where license\_id = this, 10,000+ total, followed by links to individual observations.](/static/videos/day-14-extract-columns/frame-085.jpg)
*[1:25](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=85s) One license, linked to the observations that use it*

So going back to our observations table, we can now do things like facet by license ID. And we could do this before with the strings, but now we're faceting based on these columns. And all of these license rows are now links through to that other table.

![The observations table faceted by license\_id. The facet shows the license names with counts: CC-BY-NC 18,160, a blank value 4,446, CC-BY 1,935, CC0 886, CC-BY-NC-ND 361, CC-BY-NC-SA 310, CC-BY-SA 167 and CC-BY-ND 48.](/static/videos/day-14-extract-columns/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=100s) Faceting by `license_id`*

So that one was really easy. We're gonna do a much more interesting one. Let's try and clean up those user columns. So I'm gonna go up here, I'm gonna do Extract columns

![The Table actions menu on the observations table, open with three options: Alter table, Extract columns ("Move columns into another table, linked by a foreign key") and Set label column.](/static/videos/day-14-extract-columns/frame-115.jpg)
*[1:55](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=115s) "Extract columns" in the Table actions menu*

and here I'm going to say I want to extract the user ID, the user login and the username. It suggests an awful table name, we'll just call it `users`, this new table. We'll again do `user_id` and we get to pick a label column as well. That's the label that will be displayed. Looking at this little preview, it looks like user login is the right thing for that.

![The Extract columns dialog with the new table name users, primary key "Generate id", foreign key column user\_id and label column user\_login. The preview says 26,113 rows in observations and 11,733 rows in users, with a table of the most common user\_id, user\_login and user\_name combinations and their row counts. The button reads "Extract 3 columns".](/static/videos/day-14-extract-columns/frame-140.jpg)
*[2:20](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=140s) Extracting three user columns into a `users` table*

So I click Extract three columns. And now we have a users column. And the users column has user ID and the user login and the username.

![The new users table, showing rows 1 to 100, with id, user\_id, user\_login and user\_name columns. A suggested facet for observations appears above it.](/static/videos/day-14-extract-columns/frame-145.jpg)
*[2:25](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=145s) The new `users` table*

We're now up to three tables. We've got a users table, we've got an observations table, and we've got a licenses table. Let's do one more of these. We'll do that species information. So for species, again, table actions, extract columns, scroll all the way down, we know that there's a common name, a scientific name, an iconic taxon name, and a taxon ID. Those are the things that we want to extract.

And actually when we look at this preview, that taxon ID looks to me like it's the unique identifier for that species. So we can actually say, you know what, let's use that as the primary key. Use taxon ID as the primary key.

![The Extract columns dialog with common\_name, iconic\_taxon\_name and taxon\_id ticked and a long suggested table name. The Primary key menu is open, offering Generate id, scientific\_name, common\_name, iconic\_taxon\_name and taxon\_id, with taxon\_id highlighted. The values preview lists pelican subspecies with their taxon IDs and row counts, starting with Brown Pelican, 4328, 23,358 rows.](/static/videos/day-14-extract-columns/frame-185.jpg)
*[3:05](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=185s) Choosing `taxon_id` as the primary key*

We'll just call this `species`. And let's do `species_id` as our foreign key here. And label column will have the common name. So we've set all of this up.

![The dialog with the new table name species, primary key taxon\_id, foreign key column species\_id and label column common\_name. The preview shows six rows: Pelecanus occidentalis (Brown Pelican, 4328), californicus (California Brown Pelican, 123829), urinator (Galápagos Brown Pelican, 121398), carolinensis (Eastern Brown Pelican, 122191), occidentalis (West Indian Brown Pelican, 237698) and a Tropical Pacific subspecies (560241). The button reads "Extract 4 columns".](/static/videos/day-14-extract-columns/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=195s) The species extraction, ready to run*

I'm going to extract those columns, view the data, and sure enough we now just have six species of pelican. My favorite obviously is the California brown pelican. And that one links through to all of our observations.

![The new species table. Rows include 121398 Pelecanus occidentalis urinator, Galápagos Brown Pelican; 122191 carolinensis, Eastern Brown Pelican; 123829 californicus, California Brown Pelican; 237698 occidentalis, West Indian Brown Pelican; and 560241 murphyi, Tropical Pacific Brown Pelican. Each row lists linked observations with totals such as 756, 298, 1,583, 103 and 15.](/static/videos/day-14-extract-columns/frame-205.jpg)
*[3:25](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=205s) Six species of pelican*

An individual observation now has the user ID as a foreign key, the license ID as a foreign key. And down here we've got the species ID as a foreign key as well.

![The row page for observations: 418098913, observed 2026-11-30. It lists id, uuid, observed\_on\_string, observed\_on, time\_observed\_at and time\_zone, then user\_id shown as a linked user login followed by its numeric ID.](/static/videos/day-14-extract-columns/frame-210.jpg)
*[3:30](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=210s) An individual observation*

If we go back to our observations. Sure enough we've got a whole lot less columns here, which is good. Still quite a lot of columns. And that species ID over there is now a link through to the pelican.

![The observations table scrolled right to the species\_id column, where every visible row shows a Brown Pelican label and the ID 4328. The old species\_guess column is still next to it.](/static/videos/day-14-extract-columns/frame-230.jpg)
*[3:50](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=230s) `species_id` links to the species table*

Let's drag this around. Actually a quicker way of rearranging is to use this one here. I think I don't want to see UUID at all. I'll keep the time observed at, and I want to see the user ID and keep the quality and the license, then let's move the species all the way up to the top. So species ID we'll stick all the way up here.

![The Choose columns dialog, 29 of 34 selected, with a list of ticked columns each with a drag handle. The species\_id row is being dragged upwards, past num\_identification\_disagreements and oauth\_application\_id.](/static/videos/day-14-extract-columns/frame-255.jpg)
*[4:15](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=255s) Dragging `species_id` up the list in the Choose columns dialog*

If I click Apply, we've now rearranged our table and we can see species brown pelican observed there, time zone there and the user.

![The observations table with its columns now starting species\_id, time\_observed\_at, time\_zone, user\_id. Each row shows a Brown Pelican label, a timestamp, a time zone such as Eastern Time (US &amp; Canada) and a user login label with its numeric ID.](/static/videos/day-14-extract-columns/frame-265.jpg)
*[4:25](https://www.youtube.com/watch?v=Dp9qQLwf_u8&t=265s) The rearranged table*

So that's Datasette Extract Columns feature. It's hot off the presses, I just got this working. I'm really keen on evolving Datasette into more of a tool for cleaning large volumes of data. And I think this is a really great feature to fit into that wider goal.
