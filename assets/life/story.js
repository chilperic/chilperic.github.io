// The words of the tree. One entry is one leaf. `order` is the place on the path through time.
// `sec`: how long the moment lasted, in seconds, only as an order of magnitude.
// `year`: when the leaf appears while the tree grows; leaves without a year were there all along or have no date.
// `grow`: like `year`, for a leaf whose date is not known; the date is never shown.
// `at`: where the slider starts.
// `from`: the leaves without which this one would probably look different. A judgement, not a measurement.
'use strict';
const SITE='';
const BRANCHES=[
 {id:'roots',name:'Roots: Cameroon',span:'years',lead:'Where it began.'},
 {id:'places',name:'Places',span:'years',lead:'Every place changed the question.'},
 {id:'hobbies',name:'Hobbies',span:'some hours',lead:'Small things that carry the big ones.'},
 {id:'maths',name:'Mathematics',span:'years',lead:'The questions I come back to.'},
 {id:'vision',name:'How I see the world',span:'without end',lead:'Many scales, many sides, no last answer.'},
 {id:'cells',name:'Living cells',span:'ten years',lead:'Too small to see, so I count.'},
 {id:'plants',name:'Plants',span:'years',lead:'They cannot run away, so they must choose well.'},
 {id:'sharing',name:'Sharing',span:'years',lead:'An idea grows when someone else can try it.'}];
const LEAVES=[
 {id:'bandjoun',on:'roots',order:1,name:'Bandjoun',say:'Bandjoun. The first root.',text:'A kingdom in the green highlands of western Cameroon, known for the high roofs of its palace.',play:'west',hint:'Slide along the road.',at:0,grow:2009},
 {id:'foumban',on:'roots',order:1.2,name:'Foumban',say:'Foumban. Here a king had a script invented.',text:'King Njoya wanted his people to write their own language in signs of their own.',play:'west',hint:'Slide along the road.',at:.25,grow:2009},
 {id:'bafoussam',on:'roots',order:1.4,name:'Bafoussam',say:'Bafoussam. The town where the roads of the west meet.',play:'west',hint:'Slide along the road.',at:.5,grow:2009},
 {id:'douala',on:'roots',order:2,name:'Douala',when:'2009 to 2012',scale:'three years',say:'My first strict language was geometry.',text:'I studied mathematics at the University of Douala: analysis, algebra, geometry.',play:'thales',hint:'Slide the point. The angle stays right.',sec:9.5e+07,year:2009.6},
 {id:'yaounde',on:'roots',order:2.2,name:'Yaoundé',scale:'two years',say:'One law, many fates.',text:'My master in mathematics here, from 2017 to 2019, was about populations of cells.',play:'fates',hint:'Slide to follow more populations.',sec:6e+07,year:2017.7,from:['douala']},
 {id:'ghana',on:'places',order:2.5,name:'Ghana',when:'2015 to 2016',scale:'one year',say:'Ghana. Where mathematics met the living cell.',text:'I came for a master in mathematics, at the African Institute for Mathematical Sciences and the University of Cape Coast.',play:'far',hint:'Slide to follow the way.',at:.25,sec:3.2e7,year:2015.6,from:['douala']},
 {id:'kigali',on:'places',order:8,name:'Rwanda',when:'2017 to 2019',scale:'one year and a half',sec:4.4e7,year:2018,say:'Rwanda. Mathematics took me across Africa.',play:'far',hint:'Slide to follow the way.',at:.5,text:'I worked and taught at the African Institute for Mathematical Sciences, in Cameroon and Rwanda.',from:['dividing']},
 {id:'south',on:'places',order:8.5,name:'South Africa',say:'South Africa. Where two oceans meet one land.',play:'far',hint:'Slide to follow the way.',at:.75,grow:2019.6},
 {id:'rhine',on:'places',order:9,name:'Düsseldorf',when:'Since 2019',scale:'seven years',img:'river',alt:'The Rhine near Düsseldorf',say:'I came for three years. I am still here.',sec:2.3e+08,year:2019.65,from:['fat']},
 {id:'coffee',on:'hobbies',order:25,name:'Coffee',scale:'five minutes',say:'First coffee, then a proof.',play:'cup',hint:'Slide to wait. When is it right?',sec:300},
 {id:'cooking',on:'hobbies',order:21,name:'Cooking',scale:'one evening',say:'A recipe is a model you can eat.',play:'salt',hint:'Slide to add salt.',sec:9000},
 {id:'seed',on:'hobbies',order:24,name:'Plants at home',scale:'some weeks',img:'avocado',alt:'An avocado stone growing roots in a glass',tall:1,say:'Roots first. Then we will see.',sec:4e+06},
 {id:'ring',on:'hobbies',order:26,name:'Training',scale:'one minute',say:'How long can I hold on?',play:'grip',hint:'Slide to hold on longer.',sec:60},
 {id:'trail',on:'hobbies',order:20.4,name:'Hiking',scale:'one day',say:'How far is far enough?',play:'steps',hint:'Slide to walk with smaller steps.',sec:30000},
 {id:'run',on:'hobbies',order:20.5,name:'Running',scale:'some minutes',say:'Start fast, or save something for the end?',play:'pace',hint:'Slide to run faster.',link:['Try it with a model',SITE+'passions.html#sport'],sec:1500},
 {id:'cantor',on:'maths',order:22,name:'Infinity',when:'Still asking',scale:'without end',say:'However long the list, one number is missing.',text:'Cantor showed it by walking down the diagonal and changing every digit.',play:'cantor',hint:'Slide down the diagonal.',link:['Do it yourself',SITE+'passions.html#infinity']},
 {id:'goedel',on:'maths',order:23,name:'Gödel',when:'Still asking',scale:'without end',say:'Add a rule, and a new question slips out.',text:'No consistent set of rules that we can write down proves every truth of arithmetic.',play:'goedel',hint:'Slide to add rules.',link:['What can we know?',SITE+'passions.html#know']},
 {id:'stopping',on:'maths',order:19,name:'When to stop',when:'Still asking',scale:'one moment',say:'Knowing when to stop is also knowledge.',text:'More thinking helps less and less, and it always costs time.',play:'stop',hint:'Slide to think longer.',link:['When do I stop?',SITE+'passions.html#stop'],sec:1},
 {id:'scales',on:'vision',order:27,name:'One world',say:'I see no wall between nature and society.',text:'Each level is made of the one below, and still asks questions of its own.',play:'scales',hint:'Slide from a molecule to the Earth.',link:['How the sciences hold each other',SITE+'chilperic_ode_solver/sciences.html']},
 {id:'together',on:'vision',order:28,name:'Together',say:'Nobody leads, and still they find a way.',text:'Many parts act on each other, until the whole does something that no part does alone.',play:'swarm',hint:'Slide: each one listens more to its neighbours.',link:['Who leads the swarm?',SITE+'passions.html#complex']},
 {id:'opposites',on:'vision',order:29,name:'Opposites',say:'Opposites keep each other moving.',text:'When two forces chase each other, I look at the movement and not only at the winner.',play:'opposites',hint:'Slide to let time run.',link:['Let opposites act',SITE+'chilperic_ode_solver/run.html?m=dialectic']},
 {id:'sides',on:'vision',order:30,name:'Many sides',say:'Every view leaves something out. Mine too.',text:'One shadow is a square, another is a circle. Both are true, and neither is the thing.',play:'sides',hint:'Slide to turn the thing.',link:['Rebuild a shape from its trace',SITE+'passions.html#concept']},
 {id:'table',on:'vision',order:31,name:'One table',say:'Those who live with a decision should sit at the table.',text:'A model can say what follows from a choice. It cannot make the choice innocent.',play:'table',hint:'Slide to bring more chairs.',link:['Try to share the water',SITE+'passions.html#questions']},
 {id:'open',on:'vision',order:32,name:'No last answer',say:'I can live without an answer. I cannot live without a question.',play:'open',hint:'Slide: each question opens the next.',link:['What can be known?',SITE+'passions.html#know']},
 {id:'dividing',on:'cells',order:3,name:'Cells that divide',when:'Ghana, 2015 to 2016',scale:'a few days',say:'One cell divides. Whose family survives?',text:'In Ghana I first used mathematics on something alive: the T cells that defend us.',play:'family',hint:'Slide through the generations.',link:['How to count them',SITE+'projects/tcell.html'],sec:400000,year:2015.7,from:['ghana']},
 {id:'fat',on:'cells',order:10,name:'How we build fat',when:'2019 to 2023',scale:'three years',say:'Two carbons at a time. When is it enough?',text:'My doctoral work followed one enzyme that builds a chain and must decide when to let go.',play:'chain',hint:'Slide to make the chain longer.',link:['See the work',SITE+'projects/fatty-acid.html'],sec:9e+07,year:2019.8,from:['dividing','yaounde']},
 {id:'rhythm',on:'cells',order:15,name:'A cell finds a rhythm',when:'2025',scale:'some hours',say:'Can steady growth begin to swing?',text:'With colleagues I looked for the moment when a growing cell starts to oscillate.',play:'swing',hint:'Slide from calm to rhythm.',link:['Read the preprint','https://www.biorxiv.org/content/10.1101/2025.06.24.661369v1'],sec:20000,year:2025.45,from:['fat']},
 {id:'field',on:'plants',order:13,name:'Maize and beans',scale:'one season',say:'Maize and beans share one soil. How do they divide it?',sec:1e+07},
 {id:'pore',on:'plants',order:12,name:'The open leaf',when:'2022 to 2025',scale:'some minutes',say:'To eat, a leaf must lose water.',text:'As a postdoctoral researcher I modelled this bargain for leaves in different climates.',play:'pore',hint:'Slide to open the pores.',link:['See the leaf model',SITE+'projects/leaf-model.html'],sec:900,year:2022.85,from:['fat']},
 {id:'dry',on:'plants',order:20,name:'A dry summer',when:'Since October 2026',scale:'one season',say:'Which plant would you choose for a dry summer?',text:'This is what I work on now: traits, temperature and soil water together.',play:'dry',hint:'Slide to dry the soil.',link:['See the question',SITE+'projects/plant-logic.html'],sec:1e+07,year:2026.75,from:['pore']},
 {id:'teaching',on:'sharing',order:6,name:'Teaching',when:'Since 2017',scale:'200 hours',say:'I understand it better when someone asks why.',text:'More than 200 hours in front of students, in Africa and in Germany.',play:'hours',hint:'One stroke is one hour. Slide through them.',sec:720000,year:2017.9,from:['dividing']},
 {id:'talk',on:'sharing',order:18,name:'A talk',scale:'twenty minutes',say:'A model gets better when someone questions it.',sec:1200,from:['pore']},
 {id:'fokolab',on:'sharing',order:19.5,name:'FokoLab',when:'Since 2025',scale:'one year',img:'fokolab-map',say:'Draw your guess. Then ask the model.',link:['Open FokoLab',SITE+'chilperic_ode_solver/'],sec:3.5e+07,year:2025.95,from:['dividing','fat','pore']},
 {id:'book',on:'sharing',order:19.7,name:'A free book',when:'2026',scale:'some months',say:'What I wish I had known when I began.',text:'A book about modelling and research software. It is free.',play:'book',link:['Read the book',SITE+'chilperic_ode_solver/book.html'],sec:2e+07,year:2026.2,from:['fokolab']}];
const MEETS=[
 {id:'meet-count',a:'maths',b:'cells',ta:.52,tb:.52,name:'Chance and cells',say:'I could not see the cells divide. Probability let me count them.'},
 {id:'meet-hold',a:'hobbies',b:'maths',ta:.5,tb:.38,name:'Training and time',say:'A question from training became an equation.',link:['Try the equation',SITE+'passions.html#sport']},
 {id:'meet-carbon',a:'cells',b:'plants',ta:.36,tb:.5,name:'Liver and leaf',say:'A liver and a leaf share a problem: where should the next carbon go?'},
 {id:'meet-open',a:'plants',b:'sharing',ta:.36,tb:.5,name:'Leaf and laboratory',say:'The leaf I modelled is now one that anyone can question, in FokoLab.',link:['Open FokoLab',SITE+'chilperic_ode_solver/']}];
const BUD={id:'bud',name:'Not open yet',say:'I do not know what grows here.',text:'A bud can sleep for years and still open. So can a question.'};
