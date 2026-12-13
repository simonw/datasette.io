---
title: 'Creating tables and data entry in Datasette'
video_id: i3dfR7xm3iI
duration: "6:02"
---

Today I'm going to demonstrate how to use Datasette to create a brand new database and define tables and suchlike.

We're going to start by running Datasette, this time using `uvx`, so you don't actually even have to install it first. I'm saying `uvx --pre` to get the Datasette alpha, then `datasette sightings.db`. I'm going to create that and I'm going to log in as root.

![A terminal window in front of the Datasette website, with the command uvx --pre datasette sightings.db --create --root typed in.](/static/videos/day-3-data-entry/frame-015.jpg)
*[0:15](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=15s) Starting the Datasette alpha with `uvx`*

So we do that and click this link, and now we have a brand new empty database called sightings.

We're going to record our pelican sightings: times that we have seen a pelican. We're going to do that by creating a table. I'm going to call it `pelican_sightings`, and I'm going to give it a `datetime`, which is when we saw the pelican. Now, we can actually set a default value on that. We'll say the default will be the time right now.

I'm going to add a `location`, which can just be a string. And I'm going to add a `count` as a number, so the number of pelicans we saw. I'm going to give that one a default value of one as well.

![The Create a table in sightings dialog, scrolled to show a location column of type text and a count column of type integer, with Add column and Relationships sections below.](/static/videos/day-3-data-entry/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=55s) Adding columns in the create table dialog*

So we do all of that, and here's our table. And now we can start inserting rows. Let's pretend I saw a pelican just now and it was at Pillar Point, my local harbour. Saw one pelican, click insert, and there's that row.

![The Insert row into pelican\_sightings dialog. datetime shows default CURRENT\_TIMESTAMP, location has Pillar Point typed in, and count shows default 1.](/static/videos/day-3-data-entry/frame-070.jpg)
*[1:10](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=70s) Inserting a row, with the defaults filled in*

And I could also say, you know what, I also saw a pelican, let's say a couple of days ago at Pacifica, and I'm going to say I saw two. So here we go, we've started building a database. That's pretty great.

But you'll notice that we haven't actually captured what kind of pelican we saw. For that, we're going to create another table. I'm going to call it `species`. I'm going to give it a common name, which is a text column, and let's give it a scientific name as well.

So there we go. This is our new species table, and we'll add a couple of species. I'm going to add my favorite pelican, the California brown pelican, and I'm going to copy in its scientific name, *Pelecanus occidentalis californicus*. They are glorious birds. And just for good measure I'll add the American white pelican as well, which is *Pelecanus*... I don't even know how to pronounce that word. But there we go.

![The species table after inserting two rows: American White Pelican, Pelecanus erythrorhynchos, and California Brown Pelican, Pelecanus occidentalis californicus.](/static/videos/day-3-data-entry/frame-140.jpg)
*[2:20](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=140s) The species table with two pelicans*

So now we've got a table of species of pelicans, and we've got our original pelican sightings table. We're going to edit this table to add a column pointing to that species.

I can say alter table. I'm going to add a column. I'm going to call it `species`. And I'm going to select that this is actually a foreign key to the `species.id` column. And that's all it takes.

![The Alter table pelican\_sightings dialog with a column's advanced options open. The Foreign key menu lists no foreign key, pelican\_sightings.id (integer) and species.id (integer), with species.id highlighted.](/static/videos/day-3-data-entry/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=160s) Making the new column a foreign key to `species.id`*

It's going to say, okay, do you want to add column species? Yes, I do. So we do that, and now there is our new species column. I'll collapse the charts. We won't be doing any charts this time.

And so let's say the Pillar Point sighting was a... Now it's asking me to pick the ID, and that's not very useful, right? We have to remember that ID 1 and ID 2 are the different types of pelican.

![The Edit row dialog for sighting 1. The species field is empty and its autocomplete offers only the bare IDs 2 and 1.](/static/videos/day-3-data-entry/frame-180.jpg)
*[3:00](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=180s) Without a label, the species picker only offers IDs*

We can fix that, though, by going back to our species table and setting a label column: saying which of these columns should be the label that identifies this record. Let's do that using a common name, and then in parentheses a scientific name. So we build up this little template.

![The Set label column dialog for the species table. The A template option is selected, with the template {common\_name} ({scientific\_name}) typed in and the available column names listed beneath it.](/static/videos/day-3-data-entry/frame-205.jpg)
*[3:25](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=205s) A label template for the species table*

And now when we go back to that other table, our sightings table, and edit this row, we now get that list. So I'm going to say, yeah, that was a California brown pelican. Let's pretend that the two pelicans we saw in Pacifica were American white pelicans. I should be so lucky: they tend to hang out in the bay and not on the Pacific coast. But that's it.

And so now we've got two sightings, in Pillar Point and Pacifica, and we've got links to our pelicans.

![The pelican\_sightings table with two rows. The species column now shows links reading California Brown Pelican (Pelecanus occidentalis californicus) and American White Pelican (Pelecanus erythrorhynchos).](/static/videos/day-3-data-entry/frame-230.jpg)
*[3:50](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=230s) Sightings linked to labelled species*

If we click through to a pelican, it will show us the pelican sightings of that, again just with the ID 1. I don't like that, so I'm going to set one of those label columns. On the sightings table I'm going to give it, let's say, `{datetime}: {location}`. And it gives me a little preview down there showing what that's going to look like. So I've got that, and now when I click through to here, see, okay, that was the one sighting we've got, this sighting in Pacifica.

We're going to do one last thing. Let's try and capture something about the sort of majesty of the pelicans that we've seen. This is effectively a tagging system, but I'm going to call it adjectives. I'm going to add a relationship to a new table, and the new table will be called `adjectives`. That's all fine. I'll do that. It tells me that this is what it's going to do.

![The Review changes step of Alter table pelican\_sightings. It lists: Create table adjectives with columns id, name. Create junction table adjectives\_pelican\_sightings linking pelican\_sightings to adjectives. An Apply changes button sits below.](/static/videos/day-3-data-entry/frame-290.jpg)
*[4:50](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=290s) Reviewing the many-to-many relationship before applying it*

And that looks great to me. Click Apply changes. And here we have our adjectives column over here.

So now when we're adding or entering a pelican, we get to say things like, what does the pelican look like? I'm going to say it was a happy pelican, and it was roosting, and it looked fulfilled. And you'll see each of those are about to be added as new adjectives.

![The Edit row dialog for the Pillar Point sighting, with a Related rows section. The adjectives field shows three pills marked NEW: Happy, Roosting and Fulfilled, and a note that a new adjectives row Fulfilled will be created and linked on save.](/static/videos/day-3-data-entry/frame-310.jpg)
*[5:10](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=310s) Typing adjectives creates new rows as you go*

I click save. It's added them to this column here.

![The pelican\_sightings table after saving, with the message Updated row 1. adjectives: created 3, added 3. A new adjectives column shows Fulfilled, Roosting and Happy pills on the Pillar Point row.](/static/videos/day-3-data-entry/frame-315.jpg)
*[5:15](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=315s) The adjectives column on the sightings table*

We can click through and see all of our fulfilled pelicans. We've got a table of adjectives, because this is part of a many-to-many relationship. It all sort of falls together like that.

Because this is Datasette, all of this data is also available to export. You can pull it out as CSV or TSV. You can get a JSON API for it. All of that kind of stuff just falls out of having that data in there.

But yeah, so this is the basics of creating tables and inserting and editing data in Datasette.

And I should mention this also works on mobile. If you shrink down to mobile widths, everything adjusts and you can insert data directly from your phone. And you'll notice that the table here is now rearranged as a set of cards, because scrolling tables back and forth on mobile phones doesn't work as well.

![The browser window narrowed to phone width on the left of the screen. The Pillar Point sighting is laid out as a card, with each column name above its value and the adjectives shown as pills. The Descript recording app is visible behind it on the right.](/static/videos/day-3-data-entry/frame-350.jpg)
*[5:50](https://www.youtube.com/watch?v=i3dfR7xm3iI&t=350s) At mobile width each row becomes a card*
