# EP01 Transcript: Bonsai 2.5 on an RTX 3080? 27B Ternary Tested vs Inkling & Qwen

Video: https://youtu.be/JnkBDJFLqNc

Generated from the episode's timed caption track (`SRT`).

## [00:00] 27B parameters on an RTX 3080?

**[00:00] Adept Ferrum Vox:** Twenty-seven billion parameters. Packed into five-point-nine gigabytes. Running at ninety-four tokens per second on a five-year-old RTX 3080. Either the machine spirit has blessed us, or someone lied on the spec sheet.

**[00:18] Os Capitis IX:** Statistically, someone usually lied on the spec sheet. Especially when a release headline screams six gigabytes.

**[00:30] Adept Ferrum Vox:** Welcome to AI Data Slate. I am Adept Ferrum Vox, and this is Os Capitis Nine—my floating skull of pure cynicism. Today we are putting PrismML's brand-new Ternary Bonsai 2.5 27B through real homelab testing.

**[00:50] Os Capitis IX:** Careful with that cynicism talk, Ferrum. I have read access to your browser history. That is an awful lot of four-slice chrome toasters in your Amazon cart for a man claiming to study neural weights.

**[01:03] Adept Ferrum Vox:** That is thermal dissipation research, you rattling relic. Focus on the silicon.

**[01:10] Os Capitis IX:** Specifically: does it actually survive on RTX 3000-series silicon, what hoops does it take to run without melting your VRAM, and how does it hold up against our daily-driver local fleet—Inkling 2 Mini and Qwen?

**[01:27] Adept Ferrum Vox:** No sponsored hype, no cherry-picked cloud benchmarks. Just raw GPU telemetry, broken flags, and a head-to-head shootout.

## [01:40] What changed in Bonsai 2.5 (1.76 bpw ternary + MTP)

**[01:39] Adept Ferrum Vox:** First, what actually is Bonsai 2.5? Released November twenty-fourth by PrismML under Apache 2.0, it is a ternary-quantized version of Qwen 3.8 27B. Instead of sixteen-bit floats—which take fifty-four gigabytes—or even a four-bit quant at seventeen gigabytes, every weight is compressed to minus one, zero, or plus one.

**[02:08] Os Capitis IX:** With group-128 metadata, that lands at one-point-seven-six bits per weight—a five-point-seven-nine gibibyte GGUF file on disk. Basically a 27B brain stuffed into a 7B shoebox.

**[02:24] Adept Ferrum Vox:** Now, normal 2-bit quants turn into lobotomized parrots the moment you hand them a multi-step tool loop. Bonsai 2.0 had that exact problem—it scored sixty-point-eight percent on SWE-bench Verified and flatlined at zero on DeepSWE.

**[02:45] Os Capitis IX:** Zero percent. Even my empty cranium scores higher by accident.

**[02:51] Adept Ferrum Vox:** Bonsai 2.5 fixes the agentic collapse without adding a single byte. SWE-bench Verified jumps fifteen points to seventy-five-point-six—recovering ninety-four percent of full-precision Qwen 3.8. AppWorld rockets from fifty-one to ninety-point-five. And on tau-cubed bench, it actually edges out the full-precision base model at seventy-three-point-nine.

**[03:22] Os Capitis IX:** Plus every GGUF ships with a built-in Multi-Token Prediction draft head—speculative decoding baked right into the file for a one-point-five to one-point-eight X speedup. PrismML claims two hundred four tokens per second on a 4090. Cute. Now let's see what happens on mortal 3000-series hardware.

## [03:41] The 5.9 GB myth: real VRAM on RTX 3000-series cards

**[03:41] Os Capitis IX:** PSA for everyone eyeing that five-point-nine gigabyte headline on Reddit: that is the weights file. Not your runtime VRAM. Unless you enjoy a context window the size of a fortune cookie.

**[03:54] Adept Ferrum Vox:** We loaded the PTQ1_0 GGUF onto our gaming rig's RTX 3080 12-gigabyte card with a thirty-two-K context window and Flash Attention enabled. Total VRAM usage: eleven thousand eighty-six mebibytes out of twelve thousand two hundred eighty-eight.

**[04:16] Os Capitis IX:** Leaving a whopping one thousand six mebibytes of headroom. And before the Linux purists start chanting—yes, Windows desktop compositor was squatting on three-point-two gigabytes of that VRAM like a digital parasite. Right next to Ferrum's forty open Amazon toaster tabs.

**[04:36] Adept Ferrum Vox:** Here is the honest RTX 3000-series breakdown. On an eight-gigabyte RTX 3060 or 3070, it is tight—you are capped around four-K to eight-K context with quantized KV cache, and headless Linux is strongly recommended. On a ten-gigabyte RTX 3080, pass dash-N-P-1 for a single slot and quantize your KV cache to Q8 or 4-bit, and sixteen-to-thirty-two-K fits cleanly.

**[05:11] Os Capitis IX:** Twelve-gigabyte cards—the RTX 3060 12-gig, 3080 12-gig, and 3080 Ti—are the real sweet spot. One hundred percent GPU-resident at thirty-two-K out of the box, or sixty-four-K if you flip on Q8 KV cache. And if you own a twenty-four-gigabyte RTX 3090? Congratulations, you can run full long-context agent loops without breaking a sweat.

## [05:38] What it takes to run it, and three gotchas

**[05:37] Adept Ferrum Vox:** So can you just type ollama pull bonsai and call it a day? No. Not yet. And this is where half the early testers trip.

**[05:49] Os Capitis IX:** Gotcha number one: the five-point-nine gigabyte PTQ1_0 file and MTP draft head require PrismML's custom llama C-P-P fork—we ran their CUDA 12.4 Windows build, prism-b12232. If you want stock llama C-P-P, you need build b11556 or newer and the larger seven-point-nine gigabyte Q2_0 file. Older builds silently spit out gibberish.

**[06:20] Adept Ferrum Vox:** Gotcha number two: the mandatory flags. Always pass dash-N-G-L 99, Flash Attention on, dash-dash-jinja for native OpenAI tool calling, and dash-dash-min-p zero—because llama C-P-P's default min-p of 0.05 subtly degrades its reasoning.

**[06:46] Os Capitis IX:** And gotcha number three—the Qwen 3.8 inheritance tax. Bonsai 2.5 emits reasoning_content by default. If your client sets max_tokens to two fifty-six, it spends the entire budget thinking and returns an empty string. Give it plenty of token headroom, or explicitly disable thinking when you want raw speed.

**[07:11] Adept Ferrum Vox:** Once tuned, we tunneled the 3080's llama-server over SSH into our local-pool router on port 4020, fronted by Switchyard on port 4000. Total setup time: under twenty minutes.

## [07:27] Bonsai 2.5 vs Inkling 2 Mini vs Qwen

**[07:27] Adept Ferrum Vox:** Now for the main event: how does Bonsai 2.5 actually perform in our lab against Inkling 2 Mini and Qwen?

**[07:37] Os Capitis IX:** First, raw speed on the RTX 3080 12-gigabyte. In llama-bench, Bonsai 2.5 hits fourteen hundred ninety tokens per second on prefill, and ninety-four-point-three tokens per second on decode. Live OpenAI tool calling? Passed on the first try at ninety-point-eight tokens per second.

**[07:57] Adept Ferrum Vox:** Then we fired the exact same Python coding prompt across all three live local endpoints in our pool. Bonsai 2.5 on the 3080 finished in one-point-five-nine seconds at ninety-one-point-four tokens per second. Qwen 3.6 35B-A3B NVFP4 on our MacBook Pro took two-point-four-eight seconds at thirty-nine-point-one tokens per second. And Inkling 2 Mini 64K on Squig—which hits roughly fifty tokens per second in warm batch—spent twenty-two seconds burning its thinking budget before returning a single line of code.

**[08:43] Os Capitis IX:** Over double Qwen 3.6's decode speed and nearly double Inkling's peak batch throughput—on a GPU that was supposed to be retired two generations ago.

**[08:53] Adept Ferrum Vox:** Now let's be brutally honest about quality and context. In our nine-task local coding-agent bake-off—real multi-file repo fixes with hidden tests—Inkling 2 Mini on Squig went a spotless nine for nine, averaging twelve minutes per task. Local Qwen 3.6 scored six for nine, and Qwen 3.8 MLX hit five for seven while grinding for thirty-five minutes per task.

**[09:22] Os Capitis IX:** And notice what is not on that nine-task chart yet: Bonsai 2.5's full replay run. Why? Because on a 12-gigabyte card, thirty-two-K context caps our prompt budget around twenty-eight-K tokens. Long multi-file agent loops easily blow past thirty-two-K.

**[09:44] Adept Ferrum Vox:** Which is why we don't treat it as a single winner-take-all model. In Switchyard, Bonsai 2.5 is now our front-line fast lane for prompts under twenty-eight-K—blistering speed, zero cloud cost—and any monster context automatically overflows to Inkling 64K on Squig, then Qwen on the MacBook.

## [10:10] Verdict: who should run it

**[10:10] Adept Ferrum Vox:** The verdict? Ternary Bonsai 2.5 is the strongest and fastest local model we have ever fit on an RTX 3080 12-gigabyte. If you have a 10-to-12-gigabyte 3000-series card gathering dust, PrismML just handed it a second life as a real coding-agent workhorse.

**[10:33] Os Capitis IX:** Just remember: budget for KV cache, grab the PrismML fork, and keep a long-context fallback ready when your agent decides to read an entire monorepo.

**[10:44] Adept Ferrum Vox:** In Episode Two, we run Bonsai 2.5 through our full nine-task coding-agent bake-off, with a quantized sixty-four-K KV cache, to see if it can dethrone Inkling's nine-for-nine crown.

**[11:01] Os Capitis IX:** Os Capitis Nine telemetry archived. Subscribe to AI Data Slate before the VRAM runs out—or before Ferrum buys another toaster.
