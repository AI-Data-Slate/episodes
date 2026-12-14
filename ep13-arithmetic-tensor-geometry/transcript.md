# EP13 Transcript: OpenAI’s New Arithmetic Tensor Geometry

Video: https://youtu.be/U0CFWe21Aec

Generated from the timed caption track (`SRT`).

## [00:00] OpenAI’s new tensor geometry

**[00:00] Os Capitis IX:** The alien math engine behind OpenAI's proofs. That's my title, Adept. One Hacker News commenter wrote, arithmetic tensor geometry, whatever that is.

**[00:11] Adept Ferrum Vox:** OpenAI says the geometry of tensors grew into a theory that turned out to be useful for studying transcendence. They wrote, perhaps surprisingly. Where did you get alien from, Nine?

**[00:26] Os Capitis IX:** Where'd they get the maths?

**[00:27] Cogitator Primus:** Nineteen eighty-six. Do sit still.

## [00:32] Where the engine came from

**[00:34] Os Capitis IX:** Before we get to nineteen eighty-six, I found a line in Scientific American about AI coming up with genuinely new mathematical theory.

**[00:43] Adept Ferrum Vox:** Whose view are they reporting?

**[00:46] Os Capitis IX:** OpenAI's, according to the magazine.

**[00:47] Adept Ferrum Vox:** We couldn't find that sentence in the repository passages we read. The magazine says the company didn't respond to a request for comment. Did anyone put their name to your adjective?

**[01:02] Os Capitis IX:** David Loeffler came close. He told them it really doesn't seem to use any of the methods of contemporary number theory at all. That sounds alien to me.

**[01:12] Adept Ferrum Vox:** He's describing his unease. Who took a cooler view?

**[01:17] Os Capitis IX:** Michael Harris at Columbia wonders who'll want to study it.

**[01:20] Adept Ferrum Vox:** Your adjective's in neither quote.

**[01:23] Os Capitis IX:** I found a better one. The magazine says the work seems to borrow from computer science.

**[01:28] Cogitator Primus:** Borrowed. I can name the lender.

**[01:32] Os Capitis IX:** Go on then, your majesty. Who's the lender?

**[01:36] Cogitator Primus:** Volker Strassen introduced the asymptotic spectrum of tensors in nineteen eighty-six. He wanted to understand the cost of multiplying matrices.

**[01:46] Os Capitis IX:** Never heard of him.

**[01:47] Adept Ferrum Vox:** He will bear the loss.

**[01:49] Cogitator Primus:** In twenty seventeen, Christandl, Vrana and Zuiddam described a problem in Strassen's theory. Could you build what they called universal spectral points?

**[02:00] Os Capitis IX:** How long had that been open?

**[02:02] Cogitator Primus:** For more than thirty years. Those authors constructed the first family themselves.

**[02:09] Os Capitis IX:** I wanted the machine to walk in. Hang on, Zuiddam's back in October with Amanov and van den Berg. They wrote up OpenAI's upper bound proof and added a barrier result of their own.

**[02:21] Adept Ferrum Vox:** Nine fourths was an upper bound on the exponent of square matrix multiplication. What did OpenAI claim in November?

**[02:31] Os Capitis IX:** Exactly nine fourths over every field. That's my headline.

**[02:35] Adept Ferrum Vox:** What did you read for November?

**[02:38] Os Capitis IX:** I found the Lean statement in OpenAI's repository. That's what I'm quoting, not reporting a proof audit of our own.

**[02:45] Adept Ferrum Vox:** The October exposition covered the upper bound. It can't vouch for November.

## [02:52] The price of a shared bit

**[02:55] Os Capitis IX:** How does the engine work? One MathOverflow reader restated the November theorem but couldn't find a toy application in the papers they'd tried.

**[03:03] Cogitator Primus:** I can give you the definition. It fits on a triangle.

**[03:07] Os Capitis IX:** Draw it, then.

**[03:08] Cogitator Primus:** Put two parts of a computation at two points on a plane. OpenAI's November theorem gives them a price for sharing a bit. It's exactly the distance between them, the length of the wire.

**[03:21] Os Capitis IX:** What if three corners share the same bit?

**[03:24] Cogitator Primus:** Half the perimeter of their triangle. Now give each edge its own independent bit instead. The three wires together cost the entire perimeter.

**[03:34] Os Capitis IX:** One group chat at half the price of three separate calls.

**[03:39] Cogitator Primus:** The interesting word in the paper is forced. Every compatible system that gets the wire distances right has to give the same answer.

**[03:48] Adept Ferrum Vox:** That's the paper's claim. We've read the statement, Nine. We haven't replayed it.

**[03:54] Os Capitis IX:** Who sets the price of a tensor, then?

**[03:57] Cogitator Primus:** Start with a number attached to the tensor, called an invariant. In Strassen's rules, put two tensors in separate blocks and their invariants add. Take their tensor product and the invariants multiply.

**[04:11] Os Capitis IX:** What if I change each site separately?

**[04:14] Cogitator Primus:** Apply a linear map at each site and the invariant cannot increase.

**[04:19] Os Capitis IX:** Multiply goes in which column?

**[04:21] Cogitator Primus:** Put that under the invariant. The price is a fixed positive multiple of its binary logarithm. A logarithm turns multiplication into addition, so when you take a tensor product the prices add. Do write it down.

**[04:36] Os Capitis IX:** I had the right answer.

**[04:37] Adept Ferrum Vox:** You had the right verb, Nine. Pity about the noun.

## [04:43] From wires to numbers

**[04:45] Os Capitis IX:** December's got the same triangle with a longer name.

**[04:48] Cogitator Primus:** The December paper restates the price for points in a plane. Start with half the perimeter of their convex hull.

**[04:57] Os Capitis IX:** The fence round the outside?

**[04:59] Cogitator Primus:** Precisely, and you multiply by the number of bits the shared label carries. For two points a unit apart, one shared bit costs one.

**[05:09] Os Capitis IX:** Add a corner. Keep every side a unit long.

**[05:12] Cogitator Primus:** Half the perimeter gives three halves. The paper says the gap grows by a half with each additional tensor copy.

**[05:19] Os Capitis IX:** One bit. Nobody ships one bit.

**[05:22] Cogitator Primus:** Under the paper's approximation assumptions, sharing n bits among the corners requires at least one summand with wire capacity of at least three n over two bits, minus a lower-order term.

**[05:35] Adept Ferrum Vox:** You've gone straight to broadband, Nine. That's a price inside the mathematics.

**[05:41] Os Capitis IX:** They're asking if a small error at one place changes a bound at another. What's a place?

**[05:47] Adept Ferrum Vox:** Think of two ways to measure the same number. There's its ordinary size, and there's how divisible it is by a prime. That's our way of putting it. Can the bound survive both kinds of error?

**[06:02] Cogitator Primus:** The paper says it's stable under both a small error and an error divisible by a power of two.

**[06:08] Os Capitis IX:** Who thought of going from wires to primes? The README says an unnamed internal OpenAI model produced the manuscripts.

**[06:15] Adept Ferrum Vox:** What do the papers say?

**[06:18] Os Capitis IX:** Developed with AI.

**[06:20] Adept Ferrum Vox:** You can't say it did that alone, and I can't say people steered it.

## [06:26] From tensor geometry to Schanuel

**[06:26] Os Capitis IX:** I followed the wires to OpenAI's paper. We prove Schanuel's conjecture, they say. What does it say?

**[06:34] Adept Ferrum Vox:** The conjecture goes back to nineteen sixty-six. Take some complex numbers with no linear relation over the rationals, apart from the trivial one. Now put their exponentials in the same pile.

**[06:49] Os Capitis IX:** What am I looking for in there?

**[06:51] Cogitator Primus:** At least as many numbers as you started with, with no nonzero polynomial relation over the rationals. One consequence would be that no nonzero polynomial with rational coefficients ties e and pi together.

**[07:08] Os Capitis IX:** Hector Pasten called OpenAI's proof very short in Scientific American. The paper's only twenty-one pages long.

**[07:14] Adept Ferrum Vox:** The reported line count for the checked Lean statement and everything it imports runs to seven figures. Those are the sizes of two different artifacts.

**[07:26] Os Capitis IX:** One citation took me to a companion paper on monodromy. Look how it opens.

**[07:31] Cogitator Primus:** The Galois action on étale cohomology. It also invokes Serre's open image theorem.

**[07:38] Os Capitis IX:** Didn't Loeffler say it doesn't seem to use contemporary number theory?

**[07:42] Adept Ferrum Vox:** We don't know which proof he'd read.

**[07:45] Os Capitis IX:** Where did my triangle get to?

**[07:47] Cogitator Primus:** OpenAI's Schanuel paper says the theory enters through estimates for periods. For one step it cites Corollary seven point two of that monodromy paper. The authors say their comparison of filtrations uses arithmetic tensor geometry.

**[08:04] Os Capitis IX:** The engine's two doors down from the theorem, then.

**[08:07] Adept Ferrum Vox:** On paper. That's a chain of citations in prose. We haven't mapped the prose argument to the Lean code.

## [08:16] What the check covers

**[08:18] Os Capitis IX:** Back to Schanuel. Wikipedia's December thirteenth revision says Andrew Sutherland independently verified the result. Scientific American says external mathematicians have already verified some of the Lean proofs.

**[08:30] Adept Ferrum Vox:** We found no verifier named in the magazine. What did Sutherland report himself?

**[08:38] Os Capitis IX:** Receipts. His December twelfth update marks every listed challenge with the words, every check passes.

**[08:44] Cogitator Primus:** The replay of the whole collection with lean4lean is marked pass. A separate replay with Lean's own kernel was still marked running at that update.

**[08:55] Os Capitis IX:** If the Schanuel checks pass, does that cover my engine?

**[08:58] Adept Ferrum Vox:** The short summaries don't spell out the limits. Sutherland says he checked the statements in OpenAI's challenge files. Whether those statements say what the papers claim is a separate question those checks don't settle.

**[09:13] Os Capitis IX:** Hang on, I found the general tensor bounds in OpenAI's scope document.

**[09:17] Cogitator Primus:** Read the beginning, please. The Comparator statements do not cover the papers' general tensor bounds.

**[09:24] Os Capitis IX:** Is that a verdict against them?

**[09:25] Adept Ferrum Vox:** No. Those bounds are outside the Comparator statements described in this scope document. It doesn't settle whether the bounds have other formal versions.

**[09:37] Os Capitis IX:** But TensorCost turns up in module names in Sutherland's build list.

**[09:41] Cogitator Primus:** It does, in the list for the whole build. We haven't established which theorems in the papers those modules formalize, or whether the Schanuel theorem uses them.

**[09:52] Os Capitis IX:** Fine, I'm cutting alien. OpenAI's tensor geometry, built on borrowed maths.

**[09:58] Cogitator Primus:** Borrowed, and built on. Harris's question still stands, whether anyone will want to study it.

**[10:05] Os Capitis IX:** You just made us study it.
