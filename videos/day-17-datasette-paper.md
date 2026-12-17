---
title: 'Datasette Paper, collaborative markdown documents inside of Datasette'
video_id: tebWPfpDiNA
duration: "7:00"
---

*Today's video is presented by [Alex Garcia](https://github.com/asg017), the creator of Datasette Paper.*

[Datasette Paper](https://github.com/datasette/datasette-paper) is a [Datasette](https://datasette.io/) plugin for running collaborative markdown documents within Datasette, and we're going to try it out. Here we are running Datasette on this earthquakes SQLite file using `uvx`, and we're using the `--with` command to run Datasette Paper as a dependency.

![A terminal showing the command uvx --with datasette-paper datasette earthquakes.db --internal internal.db --root --open, split over four lines.](/static/videos/day-17-datasette-paper/frame-015.jpg)
*[0:15](https://www.youtube.com/watch?v=tebWPfpDiNA&t=15s) Running Datasette with the `datasette-paper` plugin*

Once that's up and running, we have Datasette normal with the earthquakes dataset that we'll talk about. And on the upper right hand corner, once properly configured, you'll be able to access Datasette Paper. And here are all the paper documents that I have been working on.

![The Papers page in Datasette, with buttons for My TODOs, Graph and New paper, and tabs for Active (5), Archive, Trash and Templates. The active papers are Daily Notes 12/16, My Earthquakes, Video!, Untitled and Hello!](/static/videos/day-17-datasette-paper/frame-025.jpg)
*[0:25](https://www.youtube.com/watch?v=tebWPfpDiNA&t=25s) The list of papers*

Now, if you're used to Notion or Obsidian or Google Docs, this will be fairly familiar to you. You have markdown notes. You can have things like to-do items, bold text, italics, links, to-do items, at-mentioned people, all that stuff within Datasette Paper.

![A paper called Daily Notes 12/16 with a formatting toolbar and a checklist of four tasks. One links to the My Earthquakes paper, the completed one is struck through and mentions @root, and another mentions @root and has a Dec 16 date chip.](/static/videos/day-17-datasette-paper/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=tebWPfpDiNA&t=40s) A paper with to-do items, links and mentions*

And how we're going to try it out today is we're going to work on this Datasette Paper, which are all the earthquakes that I have personally felt that are in this earthquakes dataset. Now, this earthquake dataset, this is every single USGS recorded earthquake after the year 2000 of magnitude 3.5 or higher. And me as a wee little child in Los Angeles have felt a few of these. So, we're going to find those and document them in this paper document just using my memory of vaguely whenever they happened.

![The My Earthquakes paper. It says it is based on the earthquakes database, looking at the earthquakes/events table, both shown as links. Below are two headings, "biggest one I felt: Summer of 2019" and "When I was a teenager, small but very close to me", each with a sentence of notes.](/static/videos/day-17-datasette-paper/frame-050.jpg)
*[0:50](https://www.youtube.com/watch?v=tebWPfpDiNA&t=50s) The My Earthquakes paper*

Now, the first earthquake. So, this happened in the summer of 2019. I remember because I had an internship in LA. It happened during the summertime. So, we're going to find this earthquake using the normal Datasette filters. So, here we are. This is the events table. So, one row per earthquake.

What we're going to do is we're going to filter by time, cuz I remember the summer of 2019. I'm going to look at all the earthquakes that happened after 2019, let's say June 1st. And then we're going to add another filter for any time before 2019, October 1st, to make it more summertime.

This was a fairly large earthquake. So I remember the magnitude being somewhere above a five at least. And I remember the place it happened, in Ridgecrest, California. Pretty far out in the desert. So it's pretty significant that we're able to feel that down over by LA. So I'm going to do a like filter on the place column for Ridgecrest.

Now once I apply those filters, I can see two earthquakes have come back. One on July 4th, one on July 6th. These are the two earthquakes I remember. One happened in the morning, one happened afterwards. The second one was a larger one. I was in a hamburger restaurant. The glasses were shaking. I was trying to get ketchup. It was pretty cool.

![The events table in Datasette filtered to mag greater than 5, place like %Ridgecrest% and time between 2019-06-01 and 2019-10-01. Two rows are returned: magnitude 6.4 on 2019-07-04 and magnitude 7.1 on 2019-07-06.](/static/videos/day-17-datasette-paper/frame-130.jpg)
*[2:10](https://www.youtube.com/watch?v=tebWPfpDiNA&t=130s) Two earthquakes match the filters*

Now, what I could do is in this normal Datasette table filter, I can copy this link, which encodes all the filters that we just applied. Go back to the paper document, paste it in here, and it will render that exact filter and the table of data within the paper document. That's the nice thing about this being within Datasette. It has access to all the different databases and tables that you have access to within Datasette. So we could render those right in the Datasette Paper document.

![The My Earthquakes paper with a table embedded under the Summer of 2019 heading. The table header lists the same four filters, followed by the two Ridgecrest earthquakes and an "open in Datasette" link.](/static/videos/day-17-datasette-paper/frame-156.jpg)
*[2:36](https://www.youtube.com/watch?v=tebWPfpDiNA&t=156s) The pasted link becomes an embedded table*

And we're going to do something similar for the second earthquake. So now this earthquake, I was a little bit younger. I was a teenager and it was a smaller earthquake, but it happened in a neighboring city, in the city of Brea. Now Brea doesn't have a fault or anything. So it was pretty surprising when it did happen.

So instead of using the normal Datasette table filters to find it, what I'll do here is I'll do a slash command and I'll embed a table directly in this document. I'm going to embed the same events table that we used before.

![An "Embed a table" dialog over the paper, with a search box and a list of tables from the earthquakes database: \_license, \_source and events. There is also a field for entering a path such as /db/table.](/static/videos/day-17-datasette-paper/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=tebWPfpDiNA&t=195s) Embedding a table with a slash command*

And there's actually a filter UI within this page. So I don't have to go to a new Datasette page if I don't want to. And I could do a filter in here and I will add a filter very similar to before, where the place contains the string Brea.

![A filter panel open on top of the embedded events table, set to place contains Brea. A note says "Shared view - filters are saved in the document and change what everyone sees", above Cancel and Apply for everyone buttons.](/static/videos/day-17-datasette-paper/frame-215.jpg)
*[3:35](https://www.youtube.com/watch?v=tebWPfpDiNA&t=215s) Filtering the table inside the paper*

I'll apply it. And here is the one earthquake I remember in 2014. I was a teenager, happened very close by, 5.1, again fairly small, but since it was close by we felt it pretty strongly.

![The embedded table now shows one row: a magnitude 5.1 earthquake at a depth of 5.09 km, 2km NW of Brea, CA. Below it is the next heading, "Easter Sunday when I was a kid", with the note "Epicenter was Mexico, but I still felt it in LA!"](/static/videos/day-17-datasette-paper/frame-225.jpg)
*[3:45](https://www.youtube.com/watch?v=tebWPfpDiNA&t=225s) The Brea earthquake*

And the last earthquake that I want to find is going to be a little bit harder to do. So, this is going to require a SQL query because this happened on Easter Sunday. I was a little bit younger and the epicenter was definitely in Mexico, but we felt it in LA. So, it's a pretty strong earthquake. And the way we're going to do that is we're going to use the `/sql` command to embed a SQL query within this document.

Now, this is the SQL that we're going to use to find this earthquake. It's a little bit harder to do it in the Datasette filters because this specific condition, we want to find one that happened on a Sunday. And to do that, we could use SQLite's [built-in datetime utilities](https://www.sqlite.org/lang\_datefunc.html) to filter them down by the ones that happened on a Sunday, the ones that happened in Mexico. It was a pretty strong one, too. And once we do that, we could again find the third earthquake that I remember feeling. This was a 7.2. Pretty significant. I had a cousin at the time who lived in San Diego, and it was much stronger for him than it was here for us in LA, much more north.

![A SQL query embedded under the Easter Sunday heading. It selects from events where mag is greater than 7.0, strftime('%w', time) equals '0', commented as Sunday (UTC), and place is like %Mexico%. The single result is a magnitude 7.2 earthquake on 2010-04-04, The 2010 Sierra El Mayor, B.C., Mexico.](/static/videos/day-17-datasette-paper/frame-275.jpg)
*[4:35](https://www.youtube.com/watch?v=tebWPfpDiNA&t=275s) A SQL query and its result, embedded in the paper*

So, these are the specific earthquakes I remember from the dataset. Now in this Datasette Paper, now that it is in this nice document, I could share this with other people. This specific instance isn't configured, but Datasette does have [ACL utilities and plugins](https://github.com/datasette/datasette-acl). So you could add co-workers or login or require login to add friends or anyone else or have groups of people. And Datasette Paper does accept that.

Right now these paper documents are private by default. So only the creator can see it. So only I can see this one. But if I had co-workers I could add them directly. I can instead make it so anyone could view this document if they want to. So anyone who had access to this Datasette instance to see the data can now see this paper document, if I want to share analysis or anything else rich within Datasette itself.

![The Share "My Earthquakes" dialog. Under People with access, root is the Manager, with a field to add people or groups. Under General access, "Anyone signed out" has the Viewer role, described as "Anyone not signed in can access".](/static/videos/day-17-datasette-paper/frame-320.jpg)
*[5:20](https://www.youtube.com/watch?v=tebWPfpDiNA&t=320s) Making the paper visible to everyone*

Now Datasette Paper also lets plugins add custom UI elements within paper documents. We're going to try that out here. So I'm going to run the same command that we had before, but now with this new plugins directory. This is [a custom plugin](https://gist.github.com/asg017/e1e9f2bd7ba57e8d246fa73dbf805db0) that I had an agent write.

![A terminal with the same uvx command as before, now with --plugins-dir datasette-quake-embed added before --open.](/static/videos/day-17-datasette-paper/frame-335.jpg)
*[5:35](https://www.youtube.com/watch?v=tebWPfpDiNA&t=335s) Adding a custom plugin with `--plugins-dir`*

And once we run it I have access again. You know, I can go back to my papers, go back to where I was before, and this specific plugin that we wrote, if you paste a link within a document to a specific earthquake. So, what I'm going to do here is get the link for this 6.4 for one of the earthquakes I felt back in summer 2019. If I paste a link directly to that earthquake, there's a custom UI for specifically this dataset.

![Below the embedded table is a panel titled M6.4 - Ridgecrest Earthquake Sequence. It has a map with a red dot near Ridgecrest, and details: magnitude 6.4, Strong; depth 10.5 km, Shallow; Jul 4, 2019, 10:33 AM; 0 foreshocks and 33 aftershocks within 250 km; and a link to the USGS event page.](/static/videos/day-17-datasette-paper/frame-360.jpg)
*[6:00](https://www.youtube.com/watch?v=tebWPfpDiNA&t=360s) A link to an earthquake renders as a custom panel*

What I did is I gave an agent the documentation for the Datasette Paper plugin API and I told it to write some Python and JavaScript and created a Datasette plugin. So that way it could have a UI specifically for this earthquake dataset. So now this has a little [Leaflet](https://leafletjs.com/) thing so I can zoom in and see more about it. I get more information about the depth and the magnitude. Just a nicer UI to look at.

I could do that with all these other ones too. So I can copy this link and paste it in right before. And now this is the smaller one that was much closer to me.

![A panel titled M5.1 - 2km NW of Brea, CA, below the embedded table. The map has an orange dot just east of Los Angeles. The details say magnitude 5.1, Moderate; depth 5.1 km, Shallow; Mar 28, 2014, 9:09 PM.](/static/videos/day-17-datasette-paper/frame-390.jpg)
*[6:30](https://www.youtube.com/watch?v=tebWPfpDiNA&t=390s) The same panel for the Brea earthquake*

And finally with this one right over here, for the Easter Sunday one, and I can see that it was down over in Mexico.

![A panel titled M7.2 - The 2010 Sierra El Mayor, B.C., Mexico Earthquake, below the SQL query result. The map has a red dot just south of Mexicali. The details say magnitude 7.2, Major; depth 10.0 km, Shallow; Apr 4, 2010, 3:40 PM.](/static/videos/day-17-datasette-paper/frame-401.jpg)
*[6:41](https://www.youtube.com/watch?v=tebWPfpDiNA&t=401s) The Easter Sunday earthquake*

Now Datasette Paper is still new. It's still experimental. It's in alpha. So if you have any bug reports, check out the [GitHub repository](https://github.com/datasette/datasette-paper) link in the description, or join us in the [Datasette Discord](https://datasette.io/discord) if you want to chat about different ideas or feature requests that you have. I'll be around there. Hit me up if you have anything to say.
