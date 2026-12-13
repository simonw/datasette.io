---
title: 'Datasette Apps - build custom HTML+JS apps against your data in Datasette'
video_id: nOL3aDkAjZg
duration: "4:36"
---

[Datasette Apps](https://github.com/datasette/datasette-apps) is a plugin for Datasette that lets you build little HTML and JavaScript applications directly inside Datasette that can query and represent your data in useful ways.

![The datasette-apps README on GitHub: Create apps that live inside Datasette, with installation and usage sections.](/static/videos/day-6-datasette-apps/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=5s) The datasette-apps README*

Let's build one right now. I've got here a table of 49,000 times somebody on iNaturalist saw a pelican in 2026, and I'm going to create an app about that.

![The Datasette table page for observations, with 49,643 rows. The menu in the top right is open, showing Jump to, Apps and Log out.](/static/videos/day-6-datasette-apps/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=20s) The observations table, and the Apps item in the menu*

So I can go to Apps. I'll create one, and I'll call it "Recent pelicans". That gives me an HTML and JavaScript starting point for this.

But right now this can't access any databases. You have to specifically list the databases it can talk to. So I'll give it access to that `apps` database.

![The Create app form. The name is Recent pelicans, there is an HTML editor with starter code, and a sidebar with Visibility, Data access, Query access and Network access sections. Under Data access the apps database is ticked.](/static/videos/day-6-datasette-apps/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=35s) Creating the app and granting it read-only access to the `apps` database*

And if I create that app, it shows me a little example. It sets it up so it runs a SQL query and displays the results as JSON.

We're going to edit that app again, and this time we'll do `select * from observations order by id`. I hit save and here's our observations.

![The Recent pelicans app page, with buttons for All apps, Edit app, Pin and Full screen. The app shows observation rows as raw JSON, including fields like observed\_on, user\_login and image\_url.](/static/videos/day-6-datasette-apps/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=55s) The app displaying observations as JSON*

Now they're showing up as JSON, which isn't particularly interesting. I'm going to make one more change. In here where we render it, I'm going to do `innerHTML =`, and let's do `value.map()` with `item =>`, and we'll do `<img src=` and stick in `item.image_url` (I think it was called). And at the end we'll join that like this.

![The app's HTML editor. The render function now sets element.innerHTML to value.map(item =\> an img tag with src item.image\_url).join(''), and the query is select \* from observations order by id desc limit 3.](/static/videos/day-6-datasette-apps/frame-083.jpg)
*[1:23](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=83s) Editing the render function to output image tags*

What this should do is display images of pelicans. It's not, and that's because we've got an error here: there's a CSP violation. This is a security feature of Datasette Apps. It refuses to load content from domains unless you've explicitly allowed those domains.

![A panel headed 6 errors. It alternates image-error entries, Failed to load img from inaturalist-open-data.s3.amazonaws.com, with csp-violation entries, Blocked by Content Security Policy: img-src.](/static/videos/day-6-datasette-apps/frame-090.jpg)
*[1:30](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=90s) The app's error log showing the blocked images*

I'm going to edit the app one more time, and then in network access I'm going to say you are allowed to load images from iNaturalist's S3 bucket. And here we have it. Here are the three most recent pelicans that were spotted on iNaturalist.

![The Recent pelicans app now showing three photographs of pelicans side by side.](/static/videos/day-6-datasette-apps/frame-118.jpg)
*[1:58](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=118s) Three pelican photos, loaded from the allowed origin*

But it's 2026, and writing HTML and JavaScript by hand feels a little bit old hat now. So let's throw some AI into the mix.

The easiest way to build an app using Datasette Apps is to copy this prompt into your AI assistant of choice. This is a prompt that explains all of the things that an AI tool needs to build one of these applications, like what APIs are available and those restrictions on where you can load things from. It even throws in a full copy of the database schema, so that the AI model knows what information is available to it.

![The Show full prompt section of the edit page. The prompt begins Build a Datasette HTML app, App name: Recent pelicans, then lists important limitations of the sandboxed iframe and its Content Security Policy.](/static/videos/day-6-datasette-apps/frame-130.jpg)
*[2:10](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=130s) The generated prompt, expanded*

So I'm going to copy that prompt to my clipboard, fire up Claude, paste that in and say "Build a much cooler app" and see what happens.

Claude's thought about it for a little while. It says it's building a richer version: a hero showing the latest sighting, a sightings map with coastlines, an activity timeline. This sounds pretty good. Let's see how well it does. Notably it says "First I'll get public-domain coastline data so the map works without any tile server". It's working around that limitation that says it can't load additional assets.

And here we go. It looks like Claude's built us a new application.

![Claude with the conversation on the left, where it describes the richer version it built and how it tested it, and on the right a preview of recent-pelicans.html with a Copy button. The preview shows a dark Recent pelicans design and the message datasette is not defined.](/static/videos/day-6-datasette-apps/frame-178.jpg)
*[2:58](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=178s) Claude's finished `recent-pelicans.html`, ready to copy*

I'm going to hit that copy button up here, switch back over here, paste this into the dialog and hit save app. And here it is. This is a brand new application that Claude has built based on that prompt.

![The new app inside Datasette. A dark hero area shows the latest sighting, an Australian Pelican, with counts: 49,643 sightings, 16 species, 20,695 observers and 18,320 places. Below are a world map of sightings and a bar chart of sightings by month.](/static/videos/day-6-datasette-apps/frame-200.jpg)
*[3:20](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=200s) The app Claude built, running in Datasette*

It's pretty good. It's got a map with density of sightings. It's got sightings by month. I can click full screen and here's that gallery.

I wonder if I can search for my username, simon583. I can... oh, it looks like my images are not available in the application because I haven't set the right license on them, but I can view them on iNaturalist, and here is a photograph I took of some pelicans. You can even get a little map of where all of my pelican sightings were located. I saw 55 California brown pelicans there. This is pretty great.

If we hit back to get back out of full screen mode, you'll see that there's a log at the bottom which shows what queries the app was running while it was running. So this is a useful debugging tool. It means you can understand how these applications are working.

![A log of datasette-call entries below the app. Each one records a datasette.query call against the apps database with its SQL, such as counts grouped by scientific name and by month.](/static/videos/day-6-datasette-apps/frame-240.jpg)
*[4:00](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=240s) The log of queries the app ran*

Applications default to private, but you can also uncheck private and make them available to other users with access to that same Datasette instance as you.

The apps that you've built show up on the apps list, but they're also available through the "Jump to" menu, which you can get to right here. So I can type "pelicans" and hit enter and I can jump straight to that application.

![Datasette's Jump to dialog with pelic typed in the search box and one result: App, Recent pelicans.](/static/videos/day-6-datasette-apps/frame-263.jpg)
*[4:23](https://www.youtube.com/watch?v=nOL3aDkAjZg&t=263s) Finding the app through the Jump to menu*

So that's Datasette Apps. If you want to try it out yourself, `datasette install datasette-apps` will install that plugin and you can start building applications against your own data.
