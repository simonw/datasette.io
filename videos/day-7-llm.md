---
title: 'The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette'
video_id: Sseapp4W3yk
duration: "5:05"
---

I'm going to demonstrate the features I added to my [LLM](https://llm.datasette.io/) command line tool over the course of 2026.

![The LLM documentation site at llm.datasette.io, showing the introduction and the Quick start section.](/static/videos/day-7-llm/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=Sseapp4W3yk&t=5s) The LLM documentation*

Let's start by installing LLM. It's `uv tool install llm`. And we can run `llm --version` to check what version we've got.

We also need to set an API key. I'm going to say `llm keys set openai` and paste in my key here. So now I can say `llm 'hello'` and the model will reply back to me and say "Hello! How can I help you today?"

![A terminal running llm 'hello', with the reply: Hello! How can I help you today?](/static/videos/day-7-llm/frame-042.jpg)
*[0:42](https://www.youtube.com/watch?v=Sseapp4W3yk&t=42s) A first prompt*

Let's do something a bit more fun: "Think hard about pelicans and tell me cool facts".

Now this is demonstrating a feature I added this year. A lot of the models these days have reasoning steps where they think about problems before they answer. The reasoning text now comes out to standard error as this light grey text, so you can see how the model thought about the problem. And then at the end is the white text where it gives you the actual response.

![The terminal part way through answering the pelican prompt. Several paragraphs of dimmed grey reasoning text are streaming out under headings such as Gathering pelican facts and Clarifying pelican pouch facts.](/static/videos/day-7-llm/frame-062.jpg)
*[1:02](https://www.youtube.com/watch?v=Sseapp4W3yk&t=62s) Reasoning text streaming in grey, before the response*

If you type `llm logs -c` you'll get the continuation of the last log, which starts with the model ID. This is GPT-6 Luna, which is the new default model. It gives you that reasoning chunk in a little bit of HTML, and then it gives you the response at the end.

![Output of llm logs -c as Markdown: Model gpt-6-luna, a Prompt heading, then a Reasoning heading containing a details element with the summary Reasoning trace.](/static/videos/day-7-llm/frame-080.jpg)
*[1:20](https://www.youtube.com/watch?v=Sseapp4W3yk&t=80s) `llm logs -c` wraps the reasoning in a `<details>` element*

If I add `-u` it also shows the token usage at the bottom. Let's copy that to our clipboard with `| pbcopy` and save that as a Gist. I do this a whole lot, because once you save these things as a Gist they become URLs that you can share with other people.

You can see the reasoning trace is tucked away in this little expandable thing here. You've got the response, and then you've got the token usage and the amount of time it took at the bottom as well.

![The same log rendered as a GitHub Gist, with Prompt, Reasoning and Response headings. The reasoning is collapsed behind a Reasoning trace disclosure triangle.](/static/videos/day-7-llm/frame-105.jpg)
*[1:45](https://www.youtube.com/watch?v=Sseapp4W3yk&t=105s) The log as a Gist, with the reasoning trace collapsed*

Now let's look at `llm openai endpoint`. I'm running a llama-server here. That's an open source server I can run locally, which serves local models. Here it's serving the brand new Qwen4-35B-A3B.

![The llama-server chat interface in a browser at localhost:8080, with a Hello there greeting and a message box showing the Qwen4 model selected.](/static/videos/day-7-llm/frame-126.jpg)
*[2:06](https://www.youtube.com/watch?v=Sseapp4W3yk&t=126s) llama-server running on localhost:8080*

I want to talk to this from LLM, so I can use this new `llm openai endpoint` command. What that lets me do is put in the URL to an OpenAI-compatible endpoint. In this case that will be `http://localhost:8080/v1`, and then I can say "hello". It requires `--model`, and the model here is `Qwen4-35B-A3B`, so I'll throw that in. And this is now responding from a model that is running directly on my laptop.

This defaults to using OpenAI's Chat Completions API. You can add `--responses` to use the newer Responses API, which means you get to see the thinking traces.

![The help for llm openai endpoint, listing the prompt, add, list, path and remove commands. Below it, a prompt without --model fails with an error, the same prompt with --model Qwen4-35B-A3B gets a reply, and a third run with --responses shows grey reasoning text before the reply.](/static/videos/day-7-llm/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=Sseapp4W3yk&t=165s) `llm openai endpoint` against the local model, then again with `--responses`*

And it's even capable of vision. I can say "describe this photo" and attach a photo I took of some pelicans. That will feed it to the model, and it returns a description of those pelicans. Let's add that `--responses` again so we can see the thinking phase that went on there.

![The command llm openai endpoint http://localhost:8080/v1 --model Qwen4-35B-A3B 'describe this photo' -a pelicans.jpg --responses. Grey reasoning text catalogues what is in the image, followed by a white paragraph describing two brown pelicans floating on rippled water.](/static/videos/day-7-llm/frame-185.jpg)
*[3:05](https://www.youtube.com/watch?v=Sseapp4W3yk&t=185s) Describing `pelicans.jpg` with the local model*

The endpoint command is great because you don't even have to have an API key to start using it. In fact, you can run `uvx llm openai endpoint` and that will run your prompt against any model you have a URL for, even without first having to install LLM.

The other thing we can do is save this as a model. I'm going to run `llm openai endpoint add` here. I'm going to add that URL and that model, and I'm going to give it the ID `q4`. And now I can do `llm -m q4 'hi'` and I'll get a response from that model.

![llm openai endpoint add with the URL, --model Qwen4-35B-A3B, --responses and --id q4. It reports Saved q4 to extra-openai-models.yaml. Then llm -m q4 'hi' shows grey reasoning and the reply: Hi there! What can I help you with today?](/static/videos/day-7-llm/frame-215.jpg)
*[3:35](https://www.youtube.com/watch?v=Sseapp4W3yk&t=215s) Saving the endpoint as a model called `q4`*

These are being logged as well. The `llm openai endpoint` command on its own doesn't log anything. Once you've added it and started using it with the regular toolchain, you start gathering these logs of everything that you did with that model.

The last thing I'll demonstrate today is a bit more about Datasette's integration with LLM. I demonstrated [Datasette Agent](https://datasette.io/advent\#2026-day-5) the other day, and Datasette Agent uses LLM. That's how it communicates with models.

As a quick reminder, I can open up Datasette Agent and pick one of the available models. Let's use GPT-6.1 Terra.

![The Datasette Agent page with its Model menu open, showing a list of more than twenty OpenAI model IDs that runs off the bottom of the window.](/static/videos/day-7-llm/frame-245.jpg)
*[4:05](https://www.youtube.com/watch?v=Sseapp4W3yk&t=245s) Datasette Agent's model menu, listing every available model*

I can say "hi there, list tables" and it will list the tables that are available in that database. It says it has no tables. I'll restart it and give it something more interesting to look at. Try now. There we go: we've got that sightings table from the other day.

But you'll notice that this was quite a confusing list of models here. A new feature: the datasette-llm plugin adds the ability to manage LLMs if you're a site administrator. So I can go in here and say that I want only the models I choose, and we're going to go with GPT-6 Luna, 6.2 Astra and 6.2 Sol. I'm going to hit Apply. I'll set the default to Luna, hit save down here, and get a little history item.

![The Manage LLMs page. Only the models I choose is selected, with gpt-6-luna, gpt-6.2-astra and gpt-6.2-sol listed, and the Default model menu is open with gpt-6-luna highlighted.](/static/videos/day-7-llm/frame-290.jpg)
*[4:50](https://www.youtube.com/watch?v=Sseapp4W3yk&t=290s) Manage LLMs: choosing three models and a default*

And now when I go back to Datasette Agent, I just get to pick from those three models.

![Datasette Agent again, with its Model menu now showing only gpt-6-luna, gpt-6.2-astra and gpt-6.2-sol.](/static/videos/day-7-llm/frame-299.jpg)
*[4:59](https://www.youtube.com/watch?v=Sseapp4W3yk&t=299s) The model menu after the change*

There are a bunch of other Datasette plugins that use LLM, and I'll be demonstrating those in future videos.
