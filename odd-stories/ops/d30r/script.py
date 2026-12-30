# HOLD CHECK
# pencil: H 0s "Nobody ever put the lead inside your pencil" (question in head: then how is it there?) | O drill fails -> "so how?" by 5 s | L your pencil / your hand / look at yours; rehook "so factories cheat"; WOW "it's a sandwich" | D built around the lead + seam proof
# foil: H "The shiny side of your foil is an accident" | O "what are you fighting about?" | L kitchen fight about sides; rehook thin foil rips; WOW your foil had a twin | D either side, only nonstick matters
HOOKS={'pencil':["Nobody ever put the lead inside your pencil.*","You can't drill a hole this long. So how did the lead get in?","Your pencil was never one piece of wood.","Every pencil you ever used is a sandwich.","This is why your pencil has a line on the end."],
'foil':["The shiny side of your foil? It's an accident.*","Your foil used to have a twin.","You've been fighting about foil for nothing.","Foil is too thin to make. So how do they make it?","Shiny side or dull side? Here's who's right."]}
R={
'pencil':[
('h',"Nobody ever put the lead inside your pencil."),
('a',"Go on, try. Drill a hole that long... and you come out the side."),
('b',"So factories cheat. They start with a flat board, and cut eight tiny grooves."),
('c',"Eight leads go in. Then glue. Then... a second board, right on top."),
('d',"It's a sandwich."),
('e',"Slice it up, and eight pencils fall out."),
('f',"So the lead never went in. The wood went around it."),
('g',"Look at the end of yours. You might still see the line."),
('z',"Found it? Comment line, follow, and send this to a friend. Because..."),
],
'foil':[
('h',"The shiny side of your foil? It's an accident."),
('a',"But your family still fights about which side touches the food."),
('b',"Here's what happened. Giant rollers squeeze metal thinner. And thinner."),
('c',"Until it's so thin... it rips."),
('d',"So they cheat. Two sheets go in, stuck together."),
('e',"The outside rubs on polished steel. Shiny. The inside only touches the other sheet. Dull."),
('f',"Then they get pulled apart. Your foil had a twin."),
('g',"So which side is right? With regular foil, either one. Only nonstick has a food side."),
('z',"Shiny or dull? Comment, follow, and send this to whoever starts that fight. Because..."),
]}
L=[]
