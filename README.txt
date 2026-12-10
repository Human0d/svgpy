svgpy
=====

a stupid tool to covert C-style function command text into svg

Usage
=====
it reads command from './cmd' then out put a .svg file

Command example
===============
dot(100,50,7,#491203,{"opacity":"1"});
/* x, y, r, colorhex, styles */

dot(50,50,90,#102982,{"opacity":"0.3"});

dot(40,40,3,red);

line(5,5,250,250,6,red);
/* startx, starty, endx, endy, linewidth, color, styles(optional) */

line(200,5,5,250,4,yellow,{"opacity":"0.5"});

=====
i dont't know why i made this thing
maybe it more like an useless interpreter actually