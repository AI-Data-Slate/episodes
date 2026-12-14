# Transcript: Why No Chat? Inkling 2 Mini Base Explained

Video: https://youtube.com/shorts/RmMsmhBZx3o

Generated from the timed caption track (`SRT`).

## [0:00] Why won't Inkling 2 Mini Base answer?

**[00:00]** Why won't this model answer you?

**[00:02]** Ask Thinking Machines' Inkling 2 Mini Base for the capital of France,

**[00:08]** and it writes Ireland and Switzerland, or turns it into a multiple-choice quiz.

**[00:14]** Is it broken?

## [0:15] Frozen before chat training (Apache 2.0)

**[00:15]** No, that's the whole point. They released this Apache 2.0 checkpoint

**[00:19]** before chat tuning or reinforcement learning.

**[00:23]** They didn't even publish a benchmark chart.

**[00:27]** Why want raw autocomplete?

## [0:30] Why builders want a clean base canvas

**[00:30]** Fine-tuning a finished chatbot means fighting the lab's assistant voice and narrowed habits.

**[00:36]** Starting at base lets you build custom characters, or test your own alignment

**[00:43]** recipe against their post-trained Inkling 2 Mini.

**[00:49]** Will it fit locally?

## [0:51] 20GB local hardware & 26.4B looped MoE

**[00:51]** It's a single 20 GB checkpoint taking text and images up to 512,000 tokens.

**[00:58]** Any 32 GB GPU or a DGX Spark runs it.

**[01:06]** What's a looped mixture of experts?

**[01:09]** 26.4 billion weights where the middle 12 layers loop three times,

**[01:15]** activating 5.4 billion parameters.

**[01:19]** They pruned two-thirds of its experts and healed it from a larger base teacher, still pre-chat.

## [1:27] How to train it (TRL / Tinker) & safety boundary

**[01:27]** How do I start customizing it?

**[01:29]** Grab the weights on Hugging Face for local TRL fine-tuning.

**[01:34]** Or run LoRA adapters and raw completions in the Tinker Cookbook.

**[01:39]** Wait, no safety guardrails?

**[01:42]** Zero safety post-training and no built-in refusals.

**[01:47]** Treat it as workshop engine parts, never a drop-in public chatbot.

**[01:54]** I'll train my own bad habits from scratch.

**[01:57]** Preferably good ones, skull. That's the path of the Machine Spirit.
