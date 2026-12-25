"""Text of the six inquiries on passions.html. In each step the visitor chooses, meets an objection, and chooses again.
The pictures and the numbers come from assets/js/reason.js. Without JavaScript every step and every reply can be read."""


def step(text, picks=(), pic="", after=False, art=""):
    """One step. picks: (label, reply). pic: name of a picture in reason.js. after: show the picture only once a choice is made. art: a finished drawing."""
    fig = f"<figure>{art}</figure>" if art else f'<figure class="play{" after" if after else ""}" data-pic="{pic}"></figure>' if pic else ""
    buttons = "".join(f'<button type="button" class="pick" aria-pressed="false">{a}</button>' for a, _ in picks)
    said = "".join(f'<p><b class="own">{a}</b> {b}</p>' for a, b in picks)
    return (f'<div class="step{" pictured" if fig else ""}"><div class="talk">{text}'
            + (f'<div class="picks" role="group" aria-label="Your answer">{buttons}</div><div class="said" aria-live="polite">{said}</div>' if picks else "")
            + f'</div>{fig}</div>')


def ask(key, title, *steps):
    return f'<section class="wrap block inquiry" id="{key}"><h2>{title}</h2>{"".join(steps)}</section>'


def now(hold, change, links):
    return (f'<p><b>What I hold for now.</b> {hold}</p><p><b>What would change my mind.</b> {change}</p><p class="further">'
            + "".join(f'<a href="{u}">{t}</a>' for t, u in links) + "</p>")


def all_six(F, art):
    return "".join((
        ask("concept", "How do concepts become possible?",
            step("<p>I live on a line. I have a clock, a ruler and an excellent memory. Today two red marks appear in front of me.</p><p>What is there?</p>",
                 (("One thing", "Then you believe in something you cannot see: a part that joins the two marks. Where did you get it?"),
                  ("Two things", "That is the careful answer. It is still a belief: you say that nothing joins them where you cannot look."),
                  ("I want to look again", "Good. But look where? On my line there is nothing else to see.")), "marks"),
            step("<p>Both of these worlds leave the same two marks. One more observation can separate them, if you may cut a little lower. Move the cut.</p><p>Then tell me: does a second look always settle it?</p>",
                 (("Yes, with enough looks", "Then take a whole diary: every width, at every moment."),
                  ("Not always", "You are right to doubt. Here is a whole diary, with every width at every moment.")), "worlds"),
            step("<p>A round body passes slowly. A tall one passes fast. Let time run and compare the marks on my line.</p><p>Which body wrote the diary?</p>",
                 (("The round one", "It could have been. The tall one writes the same diary, to the last digit."),
                  ("The tall one", "It could have been. The round one writes the same diary, to the last digit."),
                  ("The diary cannot tell", "So it is. Only size divided by speed is written in it.")), "diary"),
            step(now("You solved this because I gave you a page to look down on. On the line I have only the diary. Perhaps a new concept is the shortest story that keeps the whole diary, and then predicts tomorrow’s mark. But I do not know where the word “above” would come from.",
                     "Someone on the line who invents “above” from the diary alone, and shows me how.",
                     (("Live on the line", F + "run.html?m=line"), ("Rebuild a shape from its shadow", F + "run.html?m=shadow"))))),
        ask("same", "What survives when reality is simplified?",
            step("<p>I met this question in my master’s thesis, with T cells that divide and die. Take two dishes with 100 cells each. After five days both hold 165 cells on average.</p><p>Did the same thing happen in both?</p>",
                 (("Yes, the same", "The counts agree. Measure one more thing before you are sure."),
                  ("No", "You have not seen a difference yet. Which measurement would show it?"),
                  ("I cannot know yet", "Then ask for one more measurement.")), art=art["board"]),
            step("<p>Choose what to measure. Is one more measurement always a help?</p>",
                 (("Yes, any will do", "Try “count again on day 10”. It costs five days and tells you nothing new."),
                  ("Only the right one", "Yes. And to know which one is right, you need a second story in your head.")), "cells"),
            step(now("The count keeps one number, births minus deaths, and loses both of its parts. That is no fault, as long as the question is only “how many?”. Every simplification is made for a question. Change the question, and what was “the same” falls apart.",
                     "One summary that serves every question about these cells and is still shorter than the cells themselves.",
                     (("My T-cell project", "projects/tcell.html"), ("Two stories, one curve", F + "run.html?m=rivals"))))),
        ask("know", "Can a system understand itself?",
            step("<p>My own lab checks its results and puts a tick beside them. For one model it said: “The curves turn for ever.” The tick was green.</p><p>Do you believe it?</p>",
                 (("Yes, it was checked", "So did I. Look longer than the check did."),
                  ("Who checked the check?", "Nobody had. Look longer than the check did.")), "swing"),
            step("<p>The curves come to rest after all, only very slowly. A careful review found it. My check used a rule that says nothing in exactly this case, and it stopped looking too early. Now I have added a check for the check.</p><p>Is that enough?</p>",
                 (("Yes", "Until someone finds the mistake in that one."),
                  ("No, it never ends", "It has to end somewhere. I look for a check that can fail in a different way: a proof, another method, another person."))),
            step("<p>Kurt Gödel showed how sharp this can get. Take any set of axioms that a program could list, free of contradiction and strong enough for ordinary arithmetic. It leaves some sentence that it can neither prove nor refute. A day after he announced his first result, David Hilbert said in the same city: “We must know. We will know.”</p><p>Does Gödel’s theorem prove that a mind can never understand itself?</p>",
                 (("It does", "I call myself a Gödelian, and I have to say no. First you would have to show that a mind is such a set of axioms, and say what counts as its proofs."),
                  ("It does not", "I agree. It speaks about proofs from axioms. A mind may have limits too, but they need evidence of their own.")), art=art["mirror"]),
            step("<p>Someone you love calls your name. You know the voice before you know the words. Imagine an explanation of this moment, down to the last cell, that leaves out how it feels.</p><p>Is something missing from it?</p>",
                 (("Yes", "Then tell me what a better one would contain. More cells?"),
                  ("No", "Then would an explanation of grief be complete, if no reader ever learned from it what grief is?"),
                  ("I do not know", "Nor do I."))),
            step(now("When I say that something cannot be known, I first have to say what my observer is allowed to do. Without that, “unknowable” is only a mood.",
                     "A measurement that would come out differently if nobody were at home.",
                     (("A machine that tells only the truth", F + "run.html?m=godel"), ("What can be known?", F + "shore.html"))))),
        ask("complex", "How does matter become life and experience?",
            step("<p>Complex systems are my main interest: many parts that act on each other, until the whole does something that no part does alone. Here is a swarm that turns together.</p><p>Who leads?</p>",
                 (("One of them", "Your story draws this picture. So do the other two."),
                  ("Nobody, each follows its neighbours", "My favourite story. It draws this picture, and so do the other two."),
                  ("The wind turns them all", "Your story draws this picture. So do the other two.")), art=art["flock"]),
            step("<p>So the picture cannot decide.</p><p>What would you do?</p>",
                 (("Film them for longer", "You will see who turns first. But the first to turn is not yet the cause. It may only have felt the wind first."),
                  ("Take the front bird out", "Now you act instead of looking. If the swarm loses its way, the leader story gains. If it closes the gap and turns on, that story loses."),
                  ("Wait for still air", "If they still turn, the wind is out. Two stories are left."))),
            step("<p>Now something smaller. Two cells have the same genes, the same food and the same rules.</p><p>Do they have the same future?</p>",
                 (("Yes", "Move the slider a little to each side."),
                  ("No", "Then what makes the difference? Move the slider a little to each side.")), "switch", True),
            step(now("Here the difference lies in the past: a small push at the beginning, kept by the way the parts hold each other. So organisation can carry a history, and that is already close to life. I looked for such switches in my doctoral work, and now I ask what plants can become within the limits of water, nitrogen and heat. Whether being somebody is one more step on this road, I do not know.",
                     "For the cell: two futures that stay apart although everything inside was equal at the start. For experience: I would first need to know what to measure.",
                     (("The genetic switch", F + "run.html?m=toggle"), ("My plant project", "projects/plant-logic.html"))), art=art["avocado"])),
        ask("questions", "How does knowledge become power?",
            step("<p>Four fields share one channel. Water sinks into the ground on the way, so each field gets a fifth less than the one before it. I am asked for a fair plan. I propose six hours for everyone.</p><p>Is it fair?</p>",
                 (("Yes, everyone gets the same", "The grower of the last field answers: “The same hours. Half the water.” Try the other plans."),
                  ("No", "Then try the other plans, and tell me who loses each time."),
                  ("I would ask them first", "The grower of the last field says: “Your hours reach me half empty.” Try the plans together with them.")), "water", True),
            step("<p>Every plan is computed correctly. Each one calls something else “equal” or “good”, and in each one somebody loses.</p><p>Who should choose what counts?</p>",
                 (("The one who can calculate", "That was me, and I chose hours, because hours are easy to count."),
                  ("The four growers", "They know what I cannot see. Will the first field vote for the last one?"),
                  ("The law", "A rule that everyone can check protects the weak from favours. It also stays when the ground has changed. Who may reopen it?"))),
            step("<p>A picture has power too. I drew this one to show how two opposites chase each other. Give the curves other names.</p><p>Do they say anything about freedom?</p>",
                 (("Yes", "Then they say the same about whatever name you put there. The numbers never met the word."),
                  ("No", "The numbers never met the word. If I want to speak about freedom, I have to say what I would count, and defend it.")), "names"),
            step(now("A model can say what follows from a choice. It cannot make the choice innocent. So I want the people who live with a model at the table while the question is still open, not when the answer is ready.",
                     "A fair plan that nobody had to argue for.",
                     (("Nine sciences at one table", F + "questions.html"), ("Let opposites act on each other", F + "run.html?m=dialectic"), ("How to vote", F + "run.html?m=vote"))))),
        ask("stop", "How should we live with what we cannot know?",
            step("<p>A grower has to sow. A dry spell would kill half the harvest, and there are four chances in ten that it comes. Tomorrow there is a better forecast.</p><p>Sow today, or wait?</p>",
                 (("Sow today", "Then you save a day. See what that day would have bought."),
                  ("Wait for the forecast", "Then you pay with a day. And the day after tomorrow there is one more forecast. When will you stop?")), "sow", True),
            step("<p>My rule: I stop when no possible answer would change what I do. Then I say where I stopped.</p><p>When does this rule fail?</p>",
                 (("When the danger is not on my list", "Yes. No forecast speaks about the beetle nobody thought of. The rule only weighs questions I already have."),
                  ("When someone else pays for my waiting", "Yes. I want one more day of certainty, and the grower pays for it. The rule does not see that, so I have to."),
                  ("Never", "Then I have two cases for you. The danger that is not on the list, and the day that someone else pays for.")), art=art["border"]),
            step(now("I can live without an answer. I cannot live without a question. But a question is no excuse for making others wait.",
                     "A rule that also knows what I forgot to ask.",
                     (("Draw your own border", F + "stop.html"), ("When to stop looking", F + "run.html?m=stopping"))))),
    ))


def sport(art):
    """The question after the six. Sources: Turnes 2014, Carita 2014, Kirby 2021 (abstracts read on PubMed)."""
    return ask("sport", "And sport: when should I spend my strength?",
        step("<p>I like sport, and even there I end up with a model. You run three kilometres, as fast as you can.</p><p>What is quickest?</p>",
             (("Start fast", "Move the slider to the fast start. Then move it away again, and watch the finish."),
              ("Run evenly", "Put the slider in the middle. Then move it to either side, and watch the finish."),
              ("Finish fast", "Move the slider to the fast finish. Then move it away again, and watch the finish.")), "pace", True),
        step("<p>The model says: it makes no difference. It knows only two numbers, the speed you can hold for long and a small reserve that you spend above it. When you spend it does not matter, as long as you never drop below that speed and arrive with nothing left.</p><p>Do you believe it?</p>",
             (("Yes", "Eleven men ran until they could not go on, for about two minutes. At a similar average speed, they lasted longer with a fast start: 125 seconds instead of 114. The model cannot explain that."),
              ("No, a body is not a tank", "Then say what is missing. Perhaps breath. In a small study, the oxygen uptake of eleven runners rose sooner after a fast start, and they lasted a little longer. In fourteen cyclists it rose sooner too, but their final sprint was no better."),
              ("No, I do not run alone", "True. In two finals of the 2017 world championships, those with the most reserve left, as computed by this same model, also tended to run the fastest last lap. The model counts the reserve. It does not know that someone is running beside you."))),
        step(now("The two numbers tell me roughly what is possible. They do not tell me how to run. And if nobody measured the run? What would I miss, and what might I finally notice?",
                 "Many runners over three kilometres, each with every plan, in random order. If the finish moves with the plan, my model is too simple.",
                 (("The fast start (2014)", "https://doi.org/10.1371/journal.pone.0111621"), ("The cyclists (2014)", "https://doi.org/10.1371/journal.pone.0095202"), ("The two finals (2021)", "https://doi.org/10.1152/japplphysiol.00223.2021"))), art=art))
