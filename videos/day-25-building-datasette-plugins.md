---
title: 'How I build and release Datasette plugins'
video_id: 28nDezBQD38
duration: "10:24"
---

I'm going to demonstrate my workflow for creating new plugins for [Datasette](https://datasette.io/), starting with this [datasette-plugin cookiecutter template](https://github.com/simonw/datasette-plugin).

![The README for the datasette-plugin cookiecutter template on GitHub: "A cookiecutter template for creating new Datasette plugins", with Installation and Usage sections showing the cookiecutter gh:simonw/datasette-plugin command.](/static/videos/day-25-building-datasette-plugins/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=28nDezBQD38&t=5s) The datasette-plugin cookiecutter template*

Today we're going to create a plugin called [datasette-sparklines](https://github.com/datasette/datasette-sparklines). It's going to add those little inline graphs to the way Datasette displays tables.

So the idea of this plugin is it'll take results that look like this, where in this case we've got a package and we've got a JSON array of numbers, and it'll turn those into a little wiggly chart.

![Datasette query results with two columns, package and daily\_downloads. Each row is a package such as airtable-export, csv-diff and datasette, with a long JSON array of numbers in the daily\_downloads column.](/static/videos/day-25-building-datasette-plugins/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=28nDezBQD38&t=20s) Query results with JSON arrays of numbers*

Here's the SQL query - <a href="https://lite.datasette.io/#/content/-/query?sql=with+recursive+latest+as+(%0D%0A++select+max(date)+as+d+from+stats%0D%0A)%2C%0D%0Adays(n%2C+date)+as+(%0D%0A++select+179%2C+date(d%2C+%27-179+days%27)+from+latest%0D%0A++union+all%0D%0A++select+n+-+1%2C+date(date%2C+%27%2B1+day%27)+from+days+where+n+%3E+0%0D%0A)%2C%0D%0Apackages+as+(%0D%0A++select+package+from+stats%2C+latest%0D%0A++where+date+%3E+date(d%2C+%27-180+days%27)%0D%0A++group+by+package%0D%0A)%0D%0Aselect%0D%0A++package%2C%0D%0A++json_group_array(downloads)+as+daily_downloads%0D%0Afrom+(%0D%0A++select%0D%0A++++packages.package%2C%0D%0A++++days.date%2C%0D%0A++++coalesce(stats.downloads%2C+0)+as+downloads%0D%0A++from+packages%0D%0A++cross+join+days%0D%0A++left+join+stats%0D%0A++++on+stats.package+%3D+packages.package%0D%0A++++and+stats.date+%3D+days.date%0D%0A++order+by+packages.package%2C+days.date%0D%0A)%0D%0Agroup+by+package%0D%0Aorder+by+package">try it in Datasette Lite</a>:

```sql
with recursive latest as (
  select max(date) as d from stats
),
days(n, date) as (
  select 179, date(d, '-179 days') from latest
  union all
  select n - 1, date(date, '+1 day') from days where n > 0
),
packages as (
  select package from stats, latest
  where date > date(d, '-180 days')
  group by package
)
select
  package,
  json_group_array(downloads) as daily_downloads
from (
  select
    packages.package,
    days.date,
    coalesce(stats.downloads, 0) as downloads
  from packages
  cross join days
  left join stats
    on stats.package = packages.package
    and stats.date = days.date
  order by packages.package, days.date
)
group by package
order by package
```

So we're going to start by using our cookiecutter template here to create a skeleton for our template. I can say `uvx cookiecutter gh:simonw/datasette-plugin` and it'll ask me some questions. I'm gonna call the plugin `sparklines`, description: Turn JSON arrays of numbers into little charts.

![A terminal running uvx cookiecutter gh:simonw/datasette-plugin. The eight prompts are answered: plugin\_name sparklines, description "Turn JSON arrays of numbers into little charts", hyphenated and underscored both defaulting to sparklines, github\_username simonw, author\_name Simon Willison, and the static and templates directory options left blank.](/static/videos/day-25-building-datasette-plugins/frame-052.jpg)
*[0:52](https://www.youtube.com/watch?v=28nDezBQD38&t=52s) Answering the cookiecutter prompts*

And this has created a folder called `datasette-sparklines`. We can open that up in our text editor and see what that looks like, and it's got a pyproject file and the license and some tests, and it's ready for us to start writing code.

![The Zed editor showing the generated pyproject.toml: name "datasette-sparklines", version "0.1", the description, Apache-2.0 license, a "Framework :: Datasette" classifier, a dependency on datasette and a dev group with pytest and pytest-asyncio. The file tree on the right lists the rest of the project.](/static/videos/day-25-building-datasette-plugins/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=28nDezBQD38&t=60s) The generated pyproject.toml*

Datasette plugins are Python packages that implement [plugin hooks](https://docs.datasette.io/en/latest/plugin\_hooks.html). In this case, we've got a plugin hook called [`render_cell`](https://docs.datasette.io/en/latest/plugin\_hooks.html\#render-cell-row-value-column-table-pks-database-datasette-request-column-type), which Datasette calls every time it draws a cell in a table.

![The Plugin hooks page of the Datasette documentation, with a short example of a render\_cell hook in a highlighted code block and a list of the available plugin hooks below it.](/static/videos/day-25-building-datasette-plugins/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=28nDezBQD38&t=75s) The plugin hooks documentation*

Let's copy this example here and we'll drop it into our file.

![The plugin's \_\_init\_\_.py in the editor: from datasette import hookimpl, then a render\_cell(value, column) function decorated with @hookimpl that returns "\*" \* int(value) if the column is "stars".](/static/videos/day-25-building-datasette-plugins/frame-085.jpg)
*[1:25](https://www.youtube.com/watch?v=28nDezBQD38&t=85s) The example hook pasted into the plugin*

This plugin gets passed the value that's about to be rendered and the name of the column. We don't actually need that, and we'll just say `try: data = json.loads(value)`, `except`... we can return `None`, which means this plugin has no opinion.

And then we'll say `if all(isinstance(item, (int, float)) for item in ...` So if `isinstance(value, list)` and every one of the items in that list is an integer or a float, we're going to return `"SPARKLINE!"`

![The render\_cell(value) function now tries data = json.loads(value), returns None on json.JSONDecodeError, then checks isinstance(value, list) and that all items in data are int or float, and returns 'SPARKLINE!'.](/static/videos/day-25-building-datasette-plugins/frame-140.jpg)
*[2:20](https://www.youtube.com/watch?v=28nDezBQD38&t=140s) A first version that returns SPARKLINE!*

So this is a very quick example of what one of these plugins looks like. And now let's run it. The easiest way to run it is in the folder here. We can grab a copy of the database we're going to be using this with. And then we run `uv run datasette content.db` and if I throw in `--reload`, it'll reload Datasette any time I change that code on disk.

![A terminal running uv run datasette content.db --reload. uv reports it is using CPython 3.15.0, creating a virtual environment at .venv and installing datasette-sparklines==0.1.](/static/videos/day-25-building-datasette-plugins/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=28nDezBQD38&t=165s) Running Datasette with the plugin using uv*

We'll grab our example SQL there, run that here, and it does not seem to be doing what we expected.

![The query results on the local Datasette, still showing the raw JSON arrays of numbers in the daily\_downloads column.](/static/videos/day-25-building-datasette-plugins/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=28nDezBQD38&t=175s) The arrays are still displayed as text*

Print the value here just to make sure that it's actually being picked up. The values are printing out, so that's all correct. Add a breakpoint here. There's data. Here we go. Just make sure that this is going to be correct. Yep, that's right. And that's right as well.

![The function with a print(value) line and a breakpoint() added. The check now reads isinstance(data, list) rather than isinstance(value, list).](/static/videos/day-25-building-datasette-plugins/frame-210.jpg)
*[3:30](https://www.youtube.com/watch?v=28nDezBQD38&t=210s) The fix: check data, not value*

And now our plugin has kicked in and it says SPARKLINE! everywhere that we want to produce that sparkline.

![The query results with the daily\_downloads column showing the text SPARKLINE! for every package.](/static/videos/day-25-building-datasette-plugins/frame-215.jpg)
*[3:35](https://www.youtube.com/watch?v=28nDezBQD38&t=215s) Every array cell now says SPARKLINE!*

So now it's on us to output something here that will correctly draw that graphic. I'm going to use SVG for that and I'm going to have Claude Code write the code for me. So we can say open a folder, I'll point it at my sparklines project, and I'm going to say:

*In render\_cell, make it return an SVG of the sparkline for the numbers, make it 400px wide and 100px tall.*

![A Claude Code session started in the datasette-sparklines folder, with the prompt "In render\_cell() make it return an SVG of the sparkline for the numbers, make it 400px wide and 100px tall". Claude replies that it will look at the plugin, then make render\_cell() return a 400x100 SVG sparkline and test it. The model shown is Opus 5.6 Medium.](/static/videos/day-25-building-datasette-plugins/frame-250.jpg)
*[4:10](https://www.youtube.com/watch?v=28nDezBQD38&t=250s) Asking Claude Code for an SVG sparkline*

We're running Opus 5.6 Medium here, which is a model that came out very recently and is very capable of building Datasette plugins, although that's true of all of the leading models and has been for quite a while now.

And just like that, if we look in the code, we can see it's written a little bit of extra code, including its little `sparkline_svg` function that knows how to return that SVG. And it already knows that you need to wrap that in a `Markup` class so that it won't be escaped by Datasette.

![A sparkline\_svg(numbers) function in the editor. It works out the low value and spread, steps across the width, builds a list of x,y points and returns Markup() wrapping an svg element containing a polyline.](/static/videos/day-25-building-datasette-plugins/frame-265.jpg)
*[4:25](https://www.youtube.com/watch?v=28nDezBQD38&t=265s) The sparkline\_svg function Claude wrote*

And then we have our sparklines.

![The query results with large blue line charts in the daily\_downloads column for airtable-export, apple-notes-to-sqlite and csv-diff.](/static/videos/day-25-building-datasette-plugins/frame-280.jpg)
*[4:40](https://www.youtube.com/watch?v=28nDezBQD38&t=280s) The first sparklines, 400 pixels wide*

This is good. I think those are a little bit big. I'm going to drop this down myself to 200 by 25 with padding of 2.

![The top of the plugin file with the constants WIDTH = 200, HEIGHT = 25 and PADDING = 2 above the render\_cell function.](/static/videos/day-25-building-datasette-plugins/frame-290.jpg)
*[4:50](https://www.youtube.com/watch?v=28nDezBQD38&t=290s) Shrinking the chart size*

And so now we have a plugin. This is datasette-sparklines. It does exactly what we wanted it to do. It's ready for us to package this up and ship it to the Python Package Index.

![The query results with a small blue sparkline in the daily\_downloads column for each package, a dozen rows visible.](/static/videos/day-25-building-datasette-plugins/frame-300.jpg)
*[5:00](https://www.youtube.com/watch?v=28nDezBQD38&t=300s) Smaller sparklines for every package*

Of course, I've changed the implementation, so I'm going to say update the tests for my changes. We can look in those tests here and see it's asserting on width equals 400, height equals 100. It's just fixed that to width equals 200, height equals 25.

![tests/test\_sparklines.py in the editor. test\_render\_cell\_sparkline calls render\_cell(value) and asserts 'width="200" height="25"' is in the SVG, along with the expected points.](/static/videos/day-25-building-datasette-plugins/frame-315.jpg)
*[5:15](https://www.youtube.com/watch?v=28nDezBQD38&t=315s) The updated test*

And then in here, if we want, `uv run pytest`, it will run that test suite for us.

Okay, let's do `git init`, `git add` everything here, `git rm` - we did not mean to add that `content.db` file.

![A terminal showing git status with no commits yet. The staged new files include the two GitHub workflows, .gitignore, LICENSE, README.md, content.db, the plugin's \_\_init\_\_.py, pyproject.toml and the tests. A git rm command is being typed.](/static/videos/day-25-building-datasette-plugins/frame-335.jpg)
*[5:35](https://www.youtube.com/watch?v=28nDezBQD38&t=335s) content.db was staged by mistake*

And we should update this README as well. Any Datasette table cells containing a JSON array of integers or floating point numbers will be replaced with an inline chart.

![README.md in the editor. Under the Usage heading it now reads "Any Datasette table cells containing a JSON array of integers or floating point numbers will be replaced with an inline chart."](/static/videos/day-25-building-datasette-plugins/frame-350.jpg)
*[5:50](https://www.youtube.com/watch?v=28nDezBQD38&t=350s) Writing the Usage section of the README*

This is everything we need for that initial release. So now we need to create a GitHub repository for it. I'm going to give it the owner datasette, repository name datasette-sparklines. I'll copy in our description from earlier. I'll make it public.

![GitHub's "Create a new repository" form with the owner set to datasette, the repository name datasette-sparklines marked as available and the description "Turn JSON arrays of numbers into little charts".](/static/videos/day-25-building-datasette-plugins/frame-370.jpg)
*[6:10](https://www.youtube.com/watch?v=28nDezBQD38&t=370s) Creating the GitHub repository*

And now I can push our code up to this repository.

![The new datasette/datasette-sparklines repository on GitHub, public, with one commit, "Initial implementation", containing .github/workflows, datasette\_sparklines, tests, .gitignore, LICENSE, README.md and pyproject.toml.](/static/videos/day-25-building-datasette-plugins/frame-380.jpg)
*[6:20](https://www.youtube.com/watch?v=28nDezBQD38&t=380s) The code pushed to GitHub*

Our cookiecutter template automatically configures GitHub Actions for us, so we'll be able to run the tests on everything that we push to this repo. We can see that's just kicked in here. We can watch those tests run. They'll run by default against every current supported version of Python, so Python 3.11 all the way through Python 3.15.

![A GitHub Actions run for "Initial implementation" with the test.yml matrix showing five jobs in progress: test (3.11), test (3.12), test (3.13), test (3.14) and test (3.15).](/static/videos/day-25-building-datasette-plugins/frame-395.jpg)
*[6:35](https://www.youtube.com/watch?v=28nDezBQD38&t=395s) Tests running on five Python versions*

And there are those test\_sparklines tests, which were mostly written for us by Claude.

![The log for the test (3.15) job, with all five jobs showing green ticks. The "Run tests" step shows pytest collecting 19 items from tests/test\_sparklines.py and "19 passed in 0.55s".](/static/videos/day-25-building-datasette-plugins/frame-403.jpg)
*[6:43](https://www.youtube.com/watch?v=28nDezBQD38&t=403s) 19 tests passing on Python 3.15*

And it's green, so we now know that our code is passing its tests in GitHub Actions.

![The repository page with a tick next to the "Initial implementation" commit and a tooltip reading "success".](/static/videos/day-25-building-datasette-plugins/frame-409.jpg)
*[6:49](https://www.youtube.com/watch?v=28nDezBQD38&t=409s) A green tick on the commit*

The last remaining thing to do is to publish this to the Python Package Index. And to do that, I'll sign in with my PyPI account, authenticate with two-factor authentication. And then for this one, I'm going to publish it under the datasette organization. So I'll go to Publishing. I'll tell it about my repository. It's called datasette-sparklines. The owner is datasette on GitHub. datasette-sparklines is the repository.

![PyPI's form for adding a GitHub publisher, with tabs for GitHub, GitLab, Google and ActiveState. The PyPI Project Name is datasette-sparklines and the Owner is datasette, with Repository name, Workflow name and Environment name fields below.](/static/videos/day-25-building-datasette-plugins/frame-440.jpg)
*[7:20](https://www.youtube.com/watch?v=28nDezBQD38&t=440s) Adding a trusted publisher on PyPI*

I happen to know that `publish.yml` and `release` are the workflow and environment names from that configuration.

![The rest of the form: Repository name datasette-sparklines, Workflow name publish.yml and Environment name release, with the Add button being clicked.](/static/videos/day-25-building-datasette-plugins/frame-450.jpg)
*[7:30](https://www.youtube.com/watch?v=28nDezBQD38&t=450s) The workflow and environment names*

And now any time we publish a release on GitHub, that will be published to PyPI for us. So I'm going to call it release 0.1. That's what's in our pyproject file. And I'll release it as "Initial release. Turn JSON arrays of numbers into inline charts."

![GitHub's new release form with the release notes box containing "- Initial release. Turn JSON arrays of numbers into" as it is being typed.](/static/videos/day-25-building-datasette-plugins/frame-470.jpg)
*[7:50](https://www.youtube.com/watch?v=28nDezBQD38&t=470s) Writing the release notes*

That's it. When we click publish, the release goes live on GitHub.

![The release page for 0.1, marked Latest, with the note "Initial release. Turn JSON arrays of numbers into inline charts" and two source code assets.](/static/videos/day-25-building-datasette-plugins/frame-475.jpg)
*[7:55](https://www.youtube.com/watch?v=28nDezBQD38&t=475s) Release 0.1 on GitHub*

Our `publish.yml` action kicks into effect. That's this one here. It runs all the tests again, just to be absolutely sure that everything is working correctly. And then this deploy step will push the package out to PyPI, which makes it instantly installable for anyone who's using Datasette.

![The publish.yml workflow run triggered by the release. A test matrix box showing "0/5 jobs completed" is joined by a line to a deploy job that has not started yet.](/static/videos/day-25-building-datasette-plugins/frame-490.jpg)
*[8:10](https://www.youtube.com/watch?v=28nDezBQD38&t=490s) The publish workflow: tests, then deploy*

So I'll demonstrate that installation process using Datasette running on my own machine. If I type `datasette content.db` and refresh this page, we're now seeing that raw data, and that's because this instance of Datasette doesn't have that plugin. It's got datasette-apps and datasette-charts and all sorts of other things, but if you search for "spark", there's no sparklines plugin listed on this page.

![JSON from Datasette's list of installed plugins, showing entries for datasette-charts and datasette-apps with the hooks each one implements.](/static/videos/day-25-building-datasette-plugins/frame-515.jpg)
*[8:35](https://www.youtube.com/watch?v=28nDezBQD38&t=515s) This Datasette has other plugins, but not sparklines*

But just a few seconds later, the publish step here has run, which means that our package is live on the Python Package Index.

![The workflow run with green ticks for all five test jobs and for deploy. The deploy job's steps are listed, including Set up Python, Install dependencies, Build and Publish.](/static/videos/day-25-building-datasette-plugins/frame-525.jpg)
*[8:45](https://www.youtube.com/watch?v=28nDezBQD38&t=525s) The deploy job has finished*

We can click this link here to see it. There it is: [datasette-sparklines](https://pypi.org/project/datasette-sparklines/) is now live and available to install.

![The PyPI page for datasette-sparklines 0.1, "Turn JSON arrays of numbers into little charts", with a pip install datasette-sparklines==0.1 command and the README below.](/static/videos/day-25-building-datasette-plugins/frame-535.jpg)
*[8:55](https://www.youtube.com/watch?v=28nDezBQD38&t=535s) datasette-sparklines 0.1 on PyPI*

And so if in here I type `datasette install datasette-sparklines`, it picks that up from PyPI. We'll restart our server.

![Terminal output ending "Downloading datasette\_sparklines-0.1-py3-none-any.whl (7.2 kB)", "Installing collected packages: datasette-sparklines" and "Successfully installed datasette-sparklines-0.1", followed by datasette content.db starting a server on port 8001.](/static/videos/day-25-building-datasette-plugins/frame-545.jpg)
*[9:05](https://www.youtube.com/watch?v=28nDezBQD38&t=545s) Installing the plugin from PyPI*

And now when I refresh this page, the plugin kicks in and we've got our little sparkline charts.

![The query results in that Datasette instance, now with a small blue sparkline for each package in the daily\_downloads column.](/static/videos/day-25-building-datasette-plugins/frame-550.jpg)
*[9:10](https://www.youtube.com/watch?v=28nDezBQD38&t=550s) Sparklines from the installed plugin*

And the great thing about plugins like this is because they're pure Python, they'll work with [Datasette Lite](https://lite.datasette.io/) as well, the version of Datasette that runs in your browser using WebAssembly and Pyodide. Here's that query one more time. And if we edit the URL here and add `?install=datasette-sparklines` this will reload Datasette Lite, it'll fetch our database, it'll install Datasette, and then it'll install datasette-sparklines as well, pulling that from PyPI.

![The "Loading Datasette" screen in Datasette Lite. The steps listed include Loading Python (Pyodide), downloading fixtures.db and content.db, loading micropip and setuptools, installing Datasette, installing datasette-sparklines and Starting Datasette.](/static/videos/day-25-building-datasette-plugins/frame-580.jpg)
*[9:40](https://www.youtube.com/watch?v=28nDezBQD38&t=580s) Datasette Lite installing the plugin*

When it starts Datasette, <a href="https://lite.datasette.io/?install=datasette-sparklines#/content/-/query?sql=with+recursive+latest+as+(%0D%0A++select+max(date)+as+d+from+stats%0D%0A)%2C%0D%0Adays(n%2C+date)+as+(%0D%0A++select+179%2C+date(d%2C+%27-179+days%27)+from+latest%0D%0A++union+all%0D%0A++select+n+-+1%2C+date(date%2C+%27%2B1+day%27)+from+days+where+n+%3E+0%0D%0A)%2C%0D%0Apackages+as+(%0D%0A++select+package+from+stats%2C+latest%0D%0A++where+date+%3E+date(d%2C+%27-180+days%27)%0D%0A++group+by+package%0D%0A)%0D%0Aselect%0D%0A++package%2C%0D%0A++json_group_array(downloads)+as+daily_downloads%0D%0Afrom+(%0D%0A++select%0D%0A++++packages.package%2C%0D%0A++++days.date%2C%0D%0A++++coalesce(stats.downloads%2C+0)+as+downloads%0D%0A++from+packages%0D%0A++cross+join+days%0D%0A++left+join+stats%0D%0A++++on+stats.package+%3D+packages.package%0D%0A++++and+stats.date+%3D+days.date%0D%0A++order+by+packages.package%2C+days.date%0D%0A)%0D%0Agroup+by+package%0D%0Aorder+by+package">our plugin is now working in Datasette Lite</a> with WebAssembly as well.

![Datasette Lite showing the same query results with a sparkline for each package, from apple-notes-to-sqlite to datasette-basemap.](/static/videos/day-25-building-datasette-plugins/frame-585.jpg)
*[9:45](https://www.youtube.com/watch?v=28nDezBQD38&t=585s) The plugin working in Datasette Lite*

So that's my full process for building a plugin. Often I'll have the agents build the entire thing for me. Something I do occasionally is I will write a detailed README myself and then tell Claude Code or OpenAI Codex to implement the plugin from the README, and I find that works really well.

But all of my plugins go through the same process. I start out with a cookiecutter template, I build the basic implementation and tests, I publish them to GitHub with continuous integration to run those tests, and then I use the GitHub integration with PyPI to push them out and publish them in the Python packaging index.
