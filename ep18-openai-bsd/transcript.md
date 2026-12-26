# EP18 Transcript: OpenAI's BSD Proof, Explained: The $1M Math Problem

Video: https://youtu.be/x8u-UQH62sI

Generated from the timed caption track (`SRT`); speaker timestamps are the caption start of each speaker turn, floored to whole seconds.

## [00:00] The 1,000-Year-Old Question BSD Settles

**[00:00] Os Capitis IX:** Oi, wall box, can a right-angled triangle with tidy fraction sides have an area of exactly five?

**[00:07] Cogitator Primus:** Three halves, twenty thirds, forty-one sixths.

**[00:11] Os Capitis IX:** And an area of one?

**[00:14] Cogitator Primus:** Never, and Fermat proved it nearly four hundred years ago.

**[00:18] Os Capitis IX:** I'll make it harder. How about a hundred and fifty-seven?

**[00:23] Cogitator Primus:** There is one, but I'd sit down first.

**[00:25] Os Capitis IX:** That's not a triangle, that's a phone bill!

**[00:29] Adept Ferrum Vox:** Arabic manuscripts were listing these areas a thousand years ago. Nobody since has had a proven test that settles every whole number. In a paper dated December 19, OpenAI says there's one now.

**[00:46] Os Capitis IX:** It comes free with the big one. Scientific American ran "OpenAI just solved another million-dollar math problem."

**[00:53] Adept Ferrum Vox:** That's the Birch and Swinnerton-Dyer conjecture. The triangle's only the small print.

**[01:00] Os Capitis IX:** And who walked off with the million?

**[01:02] Adept Ferrum Vox:** Nobody has yet.

**[01:04] Cogitator Primus:** He hasn't asked what it says, you'll notice. He never asks what it says.

**[01:09] Os Capitis IX:** Fine, light up your glass, your majesty. What does it actually say?

## [01:14] Points Make Points: What Rank Counts

**[01:18] Cogitator Primus:** Take your triangle of area five. Its sides are fractions, so I can trade it for a point on this curve, and both of that point's coordinates are fractions too. The trade works both ways.

**[01:30] Os Capitis IX:** So find me the point, and you've found me the triangle.

**[01:34] Cogitator Primus:** It's an elliptic curve, and it has one party trick. Draw a line through two fraction points and it must strike the curve at a third. Flip that over, and you've a new point to use again.

**[01:46] Os Capitis IX:** Points make points make points. It's a pyramid scheme with better graphics.

**[01:50] Cogitator Primus:** It's a perfectly respectable group.

**[01:53] Os Capitis IX:** Does it ever run dry, or do they just keep coming?

**[01:56] Cogitator Primus:** On some curves you get a handful and then nothing new, and that's rank zero. At rank one they run on forever in one independent direction. At rank two there are two directions, and at rank three there are three.

**[02:11] Os Capitis IX:** Rank's the number of ways out, then.

**[02:13] Adept Ferrum Vox:** Near enough.

**[02:14] Os Capitis IX:** What's the most ways out anybody's ever found?

**[02:17] Adept Ferrum Vox:** At least thirty-two, on a curve announced in October. Nobody knows if there's a ceiling.

**[02:25] Os Capitis IX:** Right, I've got a curve here, no idea where it's been. How do you get its rank?

**[02:30] Cogitator Primus:** I go hunting for points. If I've found two directions, there may be a third further out, or I may be hunting until the sun dies. No method was guaranteed to tell me when to stop.

**[02:43] Adept Ferrum Vox:** That was the wall, and around 1960 two men in Cambridge walked round it.

## [02:51] Count on a Clock

**[02:55] Cogitator Primus:** Bryan Birch and Peter Swinnerton-Dyer had a university computer and one impertinent idea. Stop looking for fractions, and count something easier.

**[03:06] Os Capitis IX:** Easier how?

**[03:08] Cogitator Primus:** Wrap the curve onto a clock with five hours, so only remainders survive. There are just twenty-five pairs to try. Seven of them work, and one more at infinity makes eight.

**[03:21] Os Capitis IX:** A clock with five hours.

**[03:23] Cogitator Primus:** Then one with seven hours, then eleven, then prime after prime until the poor machine begs for mercy.

**[03:30] Adept Ferrum Vox:** The counts can't wander off, either. Hasse proved each one stays near the number of hours, and he said exactly how near.

**[03:39] Os Capitis IX:** I had an AI video tool animate that bit for us, to save you the bother, and it looked gorgeous.

**[03:47] Cogitator Primus:** On the thirteen-hour clock it counted thirty, and the limit is twenty-one.

**[03:52] Os Capitis IX:** It was very confident about it.

**[03:54] Adept Ferrum Vox:** They usually are.

**[03:56] Cogitator Primus:** Now divide each count by its prime, and multiply the lot together. At rank zero the total wobbles and goes nowhere. At rank one it climbs, at rank two it climbs faster, and at rank three faster still.

**[04:11] Os Capitis IX:** How much faster are we talking?

**[04:13] Cogitator Primus:** On the right axes, the slope is roughly the rank.

**[04:17] Os Capitis IX:** Hang on, it never found a single fraction. It counted leftovers on clocks, and out fell the number of ways out?

**[04:25] Cogitator Primus:** The thinking goes that every fraction point leaves a footprint on every clock. The more directions there are, the more footprints, and the more crowded the clocks.

**[04:36] Adept Ferrum Vox:** It mostly held on the curves they tried, which makes it a pattern. A pattern isn't a proof, Nine.

## [04:46] What the BSD Conjecture Says

**[04:49] Cogitator Primus:** Now pack every one of those counts into a single function, the L-function, and walk along it to the point one.

**[04:57] Os Capitis IX:** Why's he gone all quiet?

**[04:59] Adept Ferrum Vox:** It's his favourite part.

**[05:02] Cogitator Primus:** At rank zero the function misses the floor. At rank one it touches down. At rank two it lands flatter, and at rank three it lands flatter still.

**[05:14] Os Capitis IX:** The more ways out, the softer the landing.

**[05:16] Cogitator Primus:** That's the conjecture, and it says the number of directions equals the flatness of the landing. One side is about fractions and the other's about remainders. They've no business agreeing, and they do, every time anyone's looked.

**[05:32] Adept Ferrum Vox:** In 2000 the Clay Mathematics Institute put a million dollars on it. Mathematicians had a proof wherever the landing counts zero or one. Past that they had single curves, and no general method.

**[05:49] Os Capitis IX:** What goes wrong at two?

**[05:50] Cogitator Primus:** The best tool builds one point, and it only works when the landing counts one. At two it still hands you a point, but that point just goes round in circles.

**[06:00] Os Capitis IX:** I've had performance reviews like that.

**[06:04] Adept Ferrum Vox:** I wrote one of them.

## [06:06] Weak vs. Strong BSD

**[06:10] Os Capitis IX:** Then OpenAI turns up with a proof of "weak" BSD. If I'm handing over a million dollars, I want the strong one.

**[06:18] Cogitator Primus:** Zoom in on the landing. Up close, every one of these functions looks like a number times a power. The power says how flat it lands, and the number in front says how steep.

**[06:31] Os Capitis IX:** Right, flat's one thing and steep's another.

**[06:34] Cogitator Primus:** The weak version predicts the power, and the strong one predicts the number as well.

**[06:39] Os Capitis IX:** And what does it predict that from, tea leaves?

**[06:43] Cogitator Primus:** From five pieces of the curve. The size of its loops. The spacing of its points. A correction at a few awkward primes. The points that only go round in circles. And a ghost.

**[06:57] Os Capitis IX:** Sorry, did you say a ghost?

**[07:00] Cogitator Primus:** Some equations can be solved on every clock there is, and in decimals, and still have no solution in fractions. The last piece keeps track of the ones that haunt this curve, and it's called Sha.

**[07:13] Os Capitis IX:** I don't like the sound of Sha.

**[07:16] Adept Ferrum Vox:** Take a curve of rank two. The remainders say the number in front is nought point seven five nine three. The five pieces say the same, to twenty decimal places, so long as nothing's haunting it.

**[07:31] Os Capitis IX:** Then that one's proved as well, surely!

**[07:34] Adept Ferrum Vox:** That's one curve being well behaved. OpenAI's own page says that number is "undetermined in general."

**[07:42] Cogitator Primus:** They do report the full formula at rank zero and one, and over function fields, which is another country.

**[07:50] Os Capitis IX:** So they ducked the hard bit and hoped nobody would check the label!

**[07:55] Cogitator Primus:** Then check the prize as well. Andrew Wiles wrote the official problem, and the power is the conjecture. The number in front is a remark underneath.

**[08:04] Adept Ferrum Vox:** The weak one is the million-dollar one.

**[08:08] Os Capitis IX:** Who names these things?

## [08:12] How the Proof Works: Two Arguments That Meet

**[08:15] Adept Ferrum Vox:** The paper runs to eight hundred and ninety-six pages. Give us the shape of it.

**[08:22] Cogitator Primus:** To prove two counts equal, show that neither can outrun the other. Start with the points. Each independent direction forces the landing one degree flatter, so the directions can't outnumber the flatness.

**[08:36] Os Capitis IX:** That's one way round, and what about the other?

**[08:39] Cogitator Primus:** The other is the brave one. Start with nothing but the landing. Each degree of flatness gives up a direction, before anyone's found a single point. Follow each direction out, and there's a fraction point waiting for you.

**[08:53] Os Capitis IX:** It pulls points out of a landing like rabbits out of a hat.

**[08:57] Adept Ferrum Vox:** Past rank one, no general method had ever managed it.

**[09:02] Os Capitis IX:** Go on, what's the trick?

**[09:05] Cogitator Primus:** You must make a great many primes behave at once. For that, OpenAI's system built itself a new ruler.

## [09:13] What the Heck Is Arithmetic Tensor Geometry?

**[09:16] Os Capitis IX:** It's called arithmetic tensor geometry. A mathematician asked the internet about it, and I'm reading out the title, "What the heck is arithmetic tensor geometry?"

**[09:26] Adept Ferrum Vox:** That's a fair question. The term's a few weeks old, and an AI coined it.

**[09:33] Cogitator Primus:** Start with a grid of whole numbers. It has five rows, and you need all five. Now keep only odd and even. Two of the rows can be built from the others, so at the prime two, this grid loses two rows.

**[09:48] Os Capitis IX:** And at prime three?

**[09:49] Cogitator Primus:** It loses one row, then one more at five and one at thirteen. But every loss has to be paid for, and all the primes draw on the same purse. Small numbers carry a small purse.

**[10:02] Os Capitis IX:** You can't cheat at every prime at once.

**[10:05] Cogitator Primus:** That's annoyingly good.

**[10:07] Adept Ferrum Vox:** For a grid, that's textbook. The trouble starts when the grid grows a third side.

**[10:13] Cogitator Primus:** For blocks, the textbook tool is gone. OpenAI's answer is to pin each side of the block to a point on a page, and measure. If two points share one bit, the price is the distance between them.

**[10:28] Os Capitis IX:** And if three points share it, that's two distances.

**[10:32] Cogitator Primus:** It's half the way round the triangle. That makes one and a half, and not two.

**[10:38] Adept Ferrum Vox:** With that ruler, the purse comes back. Work out what each prime takes on average, then add the lot up. The size of the numbers has to cover that, however many sides you've got.

**[10:51] Os Capitis IX:** Lovely, and where does it touch BSD?

**[10:54] Cogitator Primus:** It lets one construction meet conditions at a great many primes at once. It also stands behind the Riemann hypothesis for number fields, which the paper leans on.

**[11:05] Os Capitis IX:** And does anybody know why it works that well?

**[11:07] Adept Ferrum Vox:** The mathematician with the clearest explanation I've read calls that "the biggest thing I don't understand."

**[11:15] Os Capitis IX:** He's supposed to be the expert!

**[11:18] Adept Ferrum Vox:** That's what one sounds like.

## [11:21] Is It Proved? Checked Is Not Understood

**[11:24] Os Capitis IX:** If nobody gets it, then who on Mars checked it?

**[11:27] Adept Ferrum Vox:** Andrew Sutherland at MIT set machines on it, and on five related results. He ran forty-eight checks on December 20, on computers cut off from the network, and ran the lot again on the 24th. Every one passed.

**[11:46] Os Capitis IX:** There we go then, pay the robot.

**[11:49] Cogitator Primus:** A checker confirms that each step follows from the last. There are over two million lines, and they follow. It can't tell you whether you asked the right question.

**[11:59] Adept Ferrum Vox:** For that, you need people. In this case Google DeepMind had already written the question down, and Sutherland found that OpenAI's theorem uses the same words.

**[12:13] Os Capitis IX:** So the question's right, the steps are right, and it's still not finished?

**[12:17] Adept Ferrum Vox:** It's been checked, but it hasn't been understood. Quanta wrote on the 21st that experts hadn't yet had time to take the proof apart.

**[12:27] Cogitator Primus:** Clay moved it from "unsolved" to "active" on December 23. The rules want publication, then two years, then general acceptance, and only then will Clay consider the money.

**[12:40] Os Capitis IX:** Their own president says those rules are from before AI!

**[12:45] Adept Ferrum Vox:** He did, and three weeks later Clay wrote that the principles behind them "remain valid." The understanding comes first, and the cheque comes second.

## [12:58] Two Eggs

**[13:02] Os Capitis IX:** Fine, so there's no cheque. What do I get out of it tonight?

**[13:06] Cogitator Primus:** You get your triangle, so choose a number.

**[13:10] Os Capitis IX:** Forty-one, and don't ask me why.

**[13:12] Cogitator Primus:** Take this egg, and count the points on its shell where all three coordinates are whole numbers. There are thirty-two. Now take a flatter egg, and there are sixteen. If the first is exactly twice the second, your triangle exists.

**[13:28] Os Capitis IX:** It's twice, so it exists! Where is it?

**[13:31] Cogitator Primus:** The eggs don't say where. They only promise it's out there.

**[13:36] Adept Ferrum Vox:** Jerrold Tunnell published that test in 1983. He could prove every "no," but every "yes" leaned on Birch and Swinnerton-Dyer. If OpenAI's proof stands, it can stop leaning.

**[13:51] Os Capitis IX:** Now do a hundred and fifty-seven.

**[13:53] Cogitator Primus:** The first egg has no points at all, and nor does the second. Twice nothing is nothing.

**[13:59] Os Capitis IX:** So that's how you knew about the phone bill.

**[14:02] Cogitator Primus:** I knew it was owed before I'd seen the total.

**[14:06] Os Capitis IX:** Well, I'm not splitting it.

**[14:13] Os Capitis IX:** We run the code, knock out the hype.

**[14:17] Adept Ferrum Vox:** That's the path of the Machine Spirit.
