# -*- coding: utf-8 -*-
"""自编 Web 题（补齐 8 套仿真卷缺口）：配对 match / 长答 long；
以及 19 条教师长答题（答案含中文）的英文版覆盖，保证「纯英卷子 + 纯英作答」。"""

WEB_MATCH = [
    ("Match each CSS unit with its meaning.", [
        ("px", "Fixed size in screen pixels"),
        ("em", "Relative to the font size of the element itself"),
        ("rem", "Relative to the font size of the root (html) element"),
        ("vw", "One percent of the width of the viewport"),
    ], "css-units"),

    ("Match each CSS position value with its behaviour.", [
        ("static", "Default value; the element follows the normal document flow"),
        ("relative", "Offset from its normal position while keeping its original space"),
        ("absolute", "Positioned relative to the nearest positioned ancestor"),
        ("fixed", "Positioned relative to the browser window and stays when the page scrolls"),
    ], "css-position"),

    ("Match each HTML5 semantic tag with its purpose.", [
        ("<header>", "Introductory content or navigation at the top of a page or section"),
        ("<nav>", "A block of navigation links"),
        ("<section>", "A thematic grouping of content, usually with a heading"),
        ("<footer>", "Closing content such as author, copyright or contact information"),
    ], "semantic-html"),

    ("Match each HTML5 input type with its behaviour.", [
        ("type=\"email\"", "Accepts an e-mail address and validates its format"),
        ("type=\"number\"", "Accepts numeric input, optionally with min and max limits"),
        ("type=\"date\"", "Shows a date picker and validates a date value"),
        ("type=\"file\"", "Lets the user choose a file to upload"),
    ], "forms-inputs"),

    ("Match each JavaScript array method with its behaviour.", [
        ("push()", "Adds one or more elements to the end of the array"),
        ("pop()", "Removes and returns the last element of the array"),
        ("slice()", "Returns a copy of part of the array without changing the original"),
        ("splice()", "Adds, removes or replaces elements inside the array in place"),
    ], "js-arrays"),

    ("Match each JavaScript operator with its purpose.", [
        ("===", "Compares value and type without type conversion"),
        ("!==", "True when the values differ in value or in type"),
        ("typeof", "Returns a string naming the type of a value"),
        ("instanceof", "Checks whether an object was created by a given constructor"),
    ], "js-operators"),

    ("Match each jQuery effect method with what it does.", [
        ("slideUp()", "Hides a visible element by sliding it upwards"),
        ("fadeToggle()", "Fades an element out or in depending on its current state"),
        ("animate()", "Animates CSS properties given in a property map"),
        ("stop()", "Stops the animation that is currently running on the element"),
    ], "jquery-effects"),

    ("Match each Vue instance option with its role.", [
        ("data", "Function that returns the reactive initial state"),
        ("methods", "Functions that can be called from the template and event handlers"),
        ("computed", "Cached derived value that recomputes only when its dependencies change"),
        ("watch", "Function that runs when a watched property changes"),
    ], "vue-options"),

    ("Match each CSS property or value with its effect.", [
        ("display: none", "Removes the element from the layout so it takes no space"),
        ("visibility: hidden", "Hides the element but keeps its space in the layout"),
        ("z-index", "Controls the stacking order of positioned elements"),
        ("overflow", "Defines what happens to content that is larger than its box"),
    ], "css-display"),

    ("Match each table element with its role.", [
        ("<caption>", "Displays a title above the table"),
        ("<thead>", "Groups the header rows of the table"),
        ("<tbody>", "Groups the main data rows of the table"),
        ("<tfoot>", "Groups the footer rows such as totals"),
    ], "tables-structure"),

    ("Match each DOM method or property with its purpose.", [
        ("document.createElement()", "Creates a new element node that is not yet in the document"),
        ("appendChild()", "Adds a node as the last child of a parent element"),
        ("element.remove()", "Deletes the element from the document tree"),
        ("textContent", "Reads or replaces the text inside an element"),
    ], "dom-manip"),

    ("Match each event handler attribute with when it fires.", [
        ("onclick", "When the user clicks the element"),
        ("onchange", "When the value of a form field has changed and the field loses focus"),
        ("onsubmit", "When a form is submitted"),
        ("onload", "When the page or an image has finished loading"),
    ], "js-events"),

    ("Match each CSS display value with its behaviour.", [
        ("block", "Starts on a new line and fills the available width"),
        ("inline", "Flows inside a line of text and ignores width and height"),
        ("inline-block", "Flows inline but accepts width, height and margins"),
        ("flex", "Turns the element into a flexible container for its child items"),
    ], "css-display-values"),

    ("Match each CSS selector with the elements it targets.", [
        ("div p", "All p elements inside a div at any depth"),
        ("div > p", "Only the p elements that are direct children of a div"),
        ("h1 + p", "The p element placed immediately after an h1"),
        ("h1 ~ p", "All p elements that come after an h1 inside the same parent"),
    ], "css-combinators"),

    ("Match each HTML attribute with its purpose.", [
        ("href", "Destination URL of a hyperlink"),
        ("src", "URL of an embedded resource such as an image or script"),
        ("alt", "Alternative text shown when an image cannot be displayed"),
        ("title", "Tooltip text shown when the mouse hovers over the element"),
    ], "html-attributes"),

    ("Match each form or HTTP term with its meaning.", [
        ("GET", "Appends the form data to the URL; suitable for small non-sensitive data"),
        ("POST", "Sends the data in the request body so it does not appear in the URL"),
        ("name", "Key that identifies the field in the submitted data"),
        ("value", "Initial value of a control and the value that is submitted"),
    ], "forms-http"),

    ("Match each Vue Router term with its meaning.", [
        ("<router-link>", "Creates a navigation link without reloading the page"),
        ("<router-view>", "Displays the component matched by the current route"),
        ("hash mode", "Uses a # in the URL, for example #/home"),
        ("history mode", "Uses clean URLs without #, for example /home"),
    ], "vue-router"),

    ("Match each CSS colour or background property with its effect.", [
        ("color", "Sets the colour of the text"),
        ("background-color", "Sets the background colour of the element"),
        ("background-image", "Places an image behind the content of the element"),
        ("opacity", "Sets how transparent the whole element is, from 0 to 1"),
    ], "css-color"),

    ("Match each HTML5 media or embed element with its purpose.", [
        ("<video>", "Embeds a video player with controls, autoplay and poster attributes"),
        ("<audio>", "Embeds a player for sound files such as MP3"),
        ("<iframe>", "Embeds another HTML page inside the current page"),
        ("<source>", "Provides an alternative media file for <video> or <audio>"),
    ], "html5-media"),
]


WEB_LONG = [
    ("Create a horizontal navigation bar using HTML and CSS. Use an unordered list of links, display them in one row, and add a hover effect.",
     "HTML structure: a <nav> element that contains an unordered list of links.\n"
     "| <nav class=\"menu\">\n"
     "|   <ul>\n"
     "|     <li><a href=\"index.html\">Home</a></li>\n"
     "|     <li><a href=\"about.html\">About</a></li>\n"
     "|     <li><a href=\"courses.html\">Courses</a></li>\n"
     "|     <li><a href=\"contact.html\">Contact</a></li>\n"
     "|   </ul>\n"
     "| </nav>\n"
     "CSS: remove the bullets, display the list as a flex row, style each link as a block with padding and colours, and change the background on :hover.\n"
     "| .menu ul { list-style: none; margin: 0; padding: 0; display: flex; }\n"
     "| .menu li { margin-right: 4px; }\n"
     "| .menu a  { display: block; padding: 10px 18px; background: #1f4e79;\n"
     "|            color: #fff; text-decoration: none; border-radius: 4px; }\n"
     "| .menu a:hover { background: #3a7bbf; }", "css-nav"),

    ("Write the HTML code for a table that merges cells. Use colspan to span two columns and rowspan to span two rows, and add a caption.",
     "colspan merges cells across columns and rowspan merges cells down rows. In the table below the \"Marks\" header spans the Java and Web columns, and each student name occupies one cell in the first column.\n"
     "| <table border=\"1\">\n"
     "|   <caption>Semester 1 Results</caption>\n"
     "|   <thead>\n"
     "|     <tr><th rowspan=\"2\">Name</th><th colspan=\"2\">Marks</th></tr>\n"
     "|     <tr><th>Java</th><th>Web</th></tr>\n"
     "|   </thead>\n"
     "|   <tbody>\n"
     "|     <tr><td>Li</td><td>92</td><td>88</td></tr>\n"
     "|     <tr><td>Wu</td><td>78</td><td>85</td></tr>\n"
     "|   </tbody>\n"
     "| </table>\n"
     "colspan=\"2\" makes the Marks cell cover two columns and rowspan=\"2\" makes Name cover two rows. The number of cells in each row must still add up to the number of columns of the table.", "tables-merge"),

    ("Design a course feedback form using HTML: text input, radio buttons, checkboxes, a drop-down list and a textarea, with Submit and Reset buttons.",
     "| <form action=\"submit_feedback.php\" method=\"post\">\n"
     "|   <fieldset>\n"
     "|     <legend>Course Feedback</legend>\n"
     "|     <label>Name <input type=\"text\" name=\"name\" required></label>\n"
     "|     <p>Year:\n"
     "|       <label><input type=\"radio\" name=\"year\" value=\"1\">1st</label>\n"
     "|       <label><input type=\"radio\" name=\"year\" value=\"2\">2nd</label>\n"
     "|       <label><input type=\"radio\" name=\"year\" value=\"3\">3rd</label></p>\n"
     "|     <p>Topics liked:\n"
     "|       <label><input type=\"checkbox\" name=\"topic\" value=\"java\">Java</label>\n"
     "|       <label><input type=\"checkbox\" name=\"topic\" value=\"web\">Web</label></p>\n"
     "|     <label>Rating\n"
     "|       <select name=\"rating\">\n"
     "|         <option value=\"5\">Excellent</option>\n"
     "|         <option value=\"3\">Good</option>\n"
     "|         <option value=\"1\">Poor</option>\n"
     "|       </select></label>\n"
     "|     <label>Comments <textarea name=\"comments\" rows=\"4\" cols=\"40\"></textarea></label>\n"
     "|     <button type=\"submit\">Submit</button>\n"
     "|     <button type=\"reset\">Reset</button>\n"
     "|   </fieldset>\n"
     "| </form>\n"
     "Radio buttons share the same name=\"year\" so only one can be selected; checkboxes allow several answers; <select> shows a drop-down list; <textarea> is a multi-line text box. Every control has a name so its value is sent with the form, and each <label> provides a caption linked to its control.", "forms-controls"),

    ("Explain JavaScript event handlers. Write a function that changes the background colour and the text of a <div> when a button is clicked.",
     "An event handler is a JavaScript function that runs when an event occurs on an element, such as a click, a value change, a mouse movement or page load. Handlers can be attached with an HTML attribute (onclick=\"change()\"), with an element property (btn.onclick = change) or, as best practice, with addEventListener('click', change), which allows several handlers on the same event.\n"
     "| <div id=\"box\" style=\"padding:20px;background:#eee\">Original text</div>\n"
     "| <button id=\"btn\">Change</button>\n"
     "| <script>\n"
     "| function change() {\n"
     "|   const box = document.getElementById('box');\n"
     "|   box.style.backgroundColor = 'navy';\n"
     "|   box.style.color = 'white';\n"
     "|   box.textContent = 'Changed by JavaScript';\n"
     "| }\n"
     "| document.getElementById('btn').addEventListener('click', change);\n"
     "| </script>\n"
     "The function finds the <div> with document.getElementById, changes its inline CSS through the style object and replaces its text with textContent. addEventListener keeps the HTML and the JavaScript separate and lets more than one handler be registered for the same event.", "js-events"),

    ("Explain jQuery effect methods. Write code that shows and hides a FAQ answer with a slide or fade effect when a button is clicked.",
     "jQuery provides ready-made effect methods: show() and hide() display or hide an element, toggle() switches between them, fadeIn() and fadeOut() animate the opacity, slideDown(), slideUp() and slideToggle() animate the height, and animate({properties}, speed) animates any CSS values.\n"
     "| <button id=\"toggle\">Show / Hide FAQ</button>\n"
     "| <div id=\"faq\" style=\"display:none\">\n"
     "|   <h3>What is jQuery?</h3>\n"
     "|   <p>jQuery is a JavaScript library that simplifies DOM and events.</p>\n"
     "| </div>\n"
     "| <script src=\"https://code.jquery.com/jquery-3.7.1.min.js\"></script>\n"
     "| <script>\n"
     "| $(document).ready(function () {\n"
     "|   $('#toggle').click(function () {\n"
     "|     $('#faq').slideToggle(400);   // or fadeToggle(400)\n"
     "|   });\n"
     "| });\n"
     "| </script>\n"
     "$(document).ready() waits until the DOM is loaded, $('#toggle').click(...) binds the handler to the button, and slideToggle(400) shows or hides the panel in 400 milliseconds. fadeOut(400) on a close button would hide the answer with a fade instead.", "jquery-effects"),

    ("Explain two-way data binding with v-model in Vue.js. Write a small Vue application with name and e-mail inputs that show the typed values live.",
     "v-model creates two-way data binding between a form control and a data property: typing updates the property, and changing the property in code updates the control. It is shorthand for a one-way v-bind plus an input event listener.\n"
     "| <div id=\"app\">\n"
     "|   <label>Name <input v-model=\"name\"></label>\n"
     "|   <label>Email <input type=\"email\" v-model=\"email\"></label>\n"
     "|   <p>Live preview: {{ name }} &lt;{{ email }}&gt;</p>\n"
     "|   <p v-if=\"name.trim()\">Hello, {{ name }}!</p>\n"
     "| </div>\n"
     "| <script src=\"https://unpkg.com/vue@3/dist/vue.global.js\"></script>\n"
     "| <script>\n"
     "| Vue.createApp({\n"
     "|   data() { return { name: '', email: '' }; }\n"
     "| }).mount('#app');\n"
     "| </script>\n"
     "Each keystroke in the first input updates name, so the {{ name }} interpolation and the v-if paragraph re-render immediately; the e-mail input is bound to email in the same way.", "vue-binding"),

    ("Explain list rendering with v-for and conditional rendering with v-if / v-else-if / v-else in Vue.js. Write an example that lists students and shows whether each one passed (mark at least 60).",
     "v-for renders an element once for every item of an array; v-for=\"s in students\" repeats the element, and :key=\"s.id\" gives each item a stable identity so Vue can reuse DOM nodes efficiently. v-if inserts or removes an element depending on a condition, while v-else-if and v-else add further branches. A <template v-for> wrapper is used when one item produces several root elements.\n"
     "| <div id=\"app\">\n"
     "|   <ul>\n"
     "|     <li v-for=\"s in students\" :key=\"s.id\">\n"
     "|       {{ s.name }} - {{ s.mark }}\n"
     "|       <span v-if=\"s.mark >= 60\" style=\"color:green\">Passed</span>\n"
     "|       <span v-else-if=\"s.mark >= 50\" style=\"color:orange\">Re-sit</span>\n"
     "|       <span v-else style=\"color:red\">Failed</span>\n"
     "|     </li>\n"
     "|   </ul>\n"
     "| </div>\n"
     "| <script>\n"
     "| Vue.createApp({\n"
     "|   data() { return { students: [\n"
     "|     { id: 1, name: 'Li', mark: 92 },\n"
     "|     { id: 2, name: 'Wu', mark: 55 },\n"
     "|     { id: 3, name: 'Zhao', mark: 41 } ] }; }\n"
     "| }).mount('#app');\n"
     "| </script>\n"
     "Vue creates one <li> per student, and inside each one only the branch whose condition is true is rendered.", "vue-render"),

    ("Explain how to create and remove DOM elements in JavaScript. Write code that adds a new item to a list and deletes an item when it is clicked.",
     "New nodes are created with document.createElement(), filled with textContent and inserted with appendChild() or insertBefore(). A node is removed with element.remove() or parentNode.removeChild(element).\n"
     "| <ul id=\"list\"><li>First item</li></ul>\n"
     "| <input id=\"txt\" placeholder=\"New item\">\n"
     "| <button id=\"add\">Add</button>\n"
     "| <script>\n"
     "| document.getElementById('add').onclick = function () {\n"
     "|   const input = document.getElementById('txt');\n"
     "|   if (input.value.trim() === '') return;\n"
     "|   const li = document.createElement('li');\n"
     "|   li.textContent = input.value;\n"
     "|   li.onclick = function () { this.remove(); };   // click to delete\n"
     "|   document.getElementById('list').appendChild(li);\n"
     "|   input.value = '';\n"
     "| };\n"
     "| </script>\n"
     "Each click on Add creates an <li>, gives it text and a click handler and appends it to the <ul>; clicking an item removes it from the list.", "dom-manip"),

    ("Explain the difference between display: none and visibility: hidden. Also describe the CSS display values block, inline and inline-block with a short example.",
     "display: none removes the element from the layout, so it takes no space and the following elements move up; visibility: hidden hides the element but keeps its space, leaving a gap.\n"
     "| <p id=\"a\">display: none</p>\n"
     "| <p id=\"b\">visibility: hidden</p>\n"
     "| <p>Visible paragraph</p>\n"
     "| <style>\n"
     "| #a { display: none; }\n"
     "| #b { visibility: hidden; }\n"
     "| </style>\n"
     "The display property also selects the type of box: block starts on a new line and fills the available width (div, p, h1); inline flows inside a line of text and ignores width, height and vertical margins (span, a); inline-block flows inline but accepts width, height and margins, which is useful for buttons and cards.", "css-display"),

    ("Explain HTML5 semantic elements. Write a page skeleton that uses <header>, <nav>, <main>, <section>, <article> and <footer>, and state the benefits of semantic markup.",
     "| <!DOCTYPE html>\n"
     "| <html lang=\"en\">\n"
     "| <head>\n"
     "|   <meta charset=\"UTF-8\">\n"
     "|   <title>Course Page</title>\n"
     "| </head>\n"
     "| <body>\n"
     "|   <header><h1>Java Programming</h1></header>\n"
     "|   <nav><a href=\"#\">Home</a> | <a href=\"#\">Courses</a></nav>\n"
     "|   <main>\n"
     "|     <section>\n"
     "|       <h2>Week 1</h2>\n"
     "|       <article><p>Introduction to Java.</p></article>\n"
     "|     </section>\n"
     "|   </main>\n"
     "|   <footer><p>&copy; 2026 Shihezi University</p></footer>\n"
     "| </body>\n"
     "| </html>\n"
     "<header> holds introductory content, <nav> holds navigation links, <main> is the main content, <section> groups related content, <article> is a self-contained piece of content and <footer> holds closing information. The benefit is meaning rather than appearance: screen readers and search engines understand the structure, code is easier to read and maintain, and the elements can be styled exactly like <div>.", "semantic-html"),

    ("Explain the CSS text properties text-align, text-decoration, text-transform, font-size and line-height. Give a short rule that uses them.",
     "text-align sets the horizontal alignment of text (left, right, center or justify). text-decoration adds or removes lines such as underline, overline or line-through. text-transform changes letter case: uppercase, lowercase or capitalize. font-size sets the size of the letters (for example 18px or 1.2rem). line-height sets the distance between lines of text, so 1.5 means one and a half times the font size and makes paragraphs easier to read.\n"
     "| h2 {\n"
     "|   text-align: center;\n"
     "|   text-decoration: underline;\n"
     "|   text-transform: uppercase;\n"
     "|   font-size: 20px;\n"
     "|   line-height: 1.5;\n"
     "| }\n"
     "The rule centres the heading, underlines it, displays it in capitals, makes it 20px high and sets comfortable line spacing.", "css-text"),

    ("Explain the HTML5 <video> and <audio> elements with their common attributes. Write an example of each.",
     "<video> embeds a video player and <audio> embeds an audio player; both take a src attribute or nested <source> elements with different formats. Common attributes are controls (show the play/pause buttons), autoplay, loop, muted and poster (an image shown before the video plays). Fallback text between the tags is shown by browsers that do not support the element.\n"
     "| <video src=\"intro.mp4\" width=\"320\" controls poster=\"cover.png\">\n"
     "|   Your browser does not support the video tag.\n"
     "| </video>\n"
     "| <audio src=\"lecture.mp3\" controls loop></audio>\n"
     "| <video width=\"320\" controls>\n"
     "|   <source src=\"intro.mp4\" type=\"video/mp4\">\n"
     "|   <source src=\"intro.webm\" type=\"video/webm\">\n"
     "| </video>\n"
     "The first video plays intro.mp4 with the player controls visible, the audio element plays lecture.mp3 in a loop, and the last video lets the browser choose the first format it supports.", "html5-media"),
]


# 教师长答题（原答案含中文）的纯英文版本，按 qid 覆盖
WEB_OVERRIDES = {
    "tchr-web-090": {"a": ["Each field is associated with its label using <label>. Only fields that have a name are sent on submit, and Reset restores the initial values.\n<form method=\"post\">\n  <label>Name <input name=\"student\" required></label>\n  <label>Student ID <input name=\"id\" required></label>\n  <label>Email <input type=\"email\" name=\"email\"></label>\n  <label>Phone <input type=\"tel\" name=\"tel\"></label>\n  <label>Date of birth <input type=\"date\" name=\"dob\"></label>\n  <button type=\"submit\">Submit</button>\n  <button type=\"reset\">Reset</button>\n</form>"]},
    "tchr-web-091": {"a": ["The caption gives the table a title, thead holds the column headings and tbody holds each student's marks.\n<table>\n  <caption>Semester 1 Examination Results</caption>\n  <thead><tr><th>ID</th><th>Name</th><th>Marks</th></tr></thead>\n  <tbody>\n    <tr><td>01</td><td>Li</td><td>92</td></tr>\n    <tr><td>02</td><td>Wu</td><td>86</td></tr>\n  </tbody>\n</table>"]},
    "tchr-web-092": {"a": ["JavaScript is a programming language that responds to events and manipulates the page. The example checks that the username is not empty and that the password has at least 8 characters; the real authentication is performed on the server.\n<form id=\"login\">\n  <label>Username <input name=\"user\"></label>\n  <label>Password <input type=\"password\" name=\"pwd\"></label>\n  <button>Login</button><output id=\"msg\"></output>\n</form>\n<script>\ndocument.getElementById('login').onsubmit = function(e) {\n  e.preventDefault();\n  const ok = this.elements.user.value.trim() !== '' &&\n             this.elements.pwd.value.length >= 8;\n  document.getElementById('msg').textContent =\n    ok ? 'Format OK' : 'Enter a username and a password of at least 8 characters';\n};\n</script>"]},
    "tchr-web-093": {"a": ["jQuery is a JavaScript library that simplifies DOM manipulation and event handling. After loading jQuery, hide() hides the paragraph and show() displays it again.\n<button id=\"hide\">Hide</button><button id=\"show\">Show</button>\n<p id=\"note\">Hello</p>\n<script>\n$('#hide').on('click', () => $('#note').hide());\n$('#show').on('click', () => $('#note').show());\n</script>"]},
    "tchr-web-094": {"a": ["The slides divide the selectors into three kinds. The element selector matches all tags of one type, the attribute selector filters by attribute name or value, and CSS selectors locate elements by id, class or hierarchy; the three kinds overlap in syntax.\n$('p')                  // all paragraphs\n$('input[type=email]')  // e-mail input fields\n$('#menu')              // element with the given id\n$('.item')              // elements with the given class\n$('nav a')              // links inside nav"]},
    "tchr-web-095": {"a": ["Vue.js is a progressive JavaScript framework for building user interfaces. When the button is clicked, @click changes the reactive data and the interpolation updates immediately.\n<script src=\"https://unpkg.com/vue@3/dist/vue.global.js\"></script>\n<div id=\"app\">\n  <button @click=\"count++\">Clicked {{ count }} times</button>\n</div>\n<script>\nVue.createApp({ data() { return { count: 0 }; } }).mount('#app');\n</script>"]},
    "tchr-web-096": {"a": ["The select element lets the customer choose a dish, and the number input requires at least one portion.\n<form method=\"post\">\n  <label>Name <input name=\"customer\" required></label>\n  <label>Address <input name=\"address\" required></label>\n  <label>Dish <select name=\"dish\">\n    <option>Rice</option><option>Noodles</option>\n  </select></label>\n  <label>Quantity <input name=\"qty\" type=\"number\" min=\"1\" value=\"1\"></label>\n  <button type=\"submit\">Submit</button>\n  <button type=\"reset\">Reset</button>\n</form>"]},
    "tchr-web-097": {"a": ["When jQuery is loaded, toggle() switches the same panel between hidden and shown, and 200 is the duration of the animation in milliseconds.\n<button id=\"flip\">Toggle</button><p id=\"panel\">Details</p>\n<script>\n$('#flip').on('click', () => $('#panel').toggle(200));\n</script>"]},
    "tchr-web-098": {"a": ["CSS (Cascading Style Sheets) controls the appearance and layout of web pages. Inline styles are written in the style attribute of an element, internal styles in a <style> element of the page, and external styles are linked with <link> so they can be reused by many pages.\n<p style=\"color:red\">Inline</p>\n<style>p { color: blue; }</style>\n<link rel=\"stylesheet\" href=\"site.css\">\n/* site.css */\np { color: green; }"]},
    "tchr-web-099": {"a": ["thead groups the header rows, tbody groups the data rows and tfoot groups footer rows such as totals; th is a single header cell.\n<table>\n  <thead><tr><th>Item</th><th>Qty</th></tr></thead>\n  <tbody><tr><td>Book</td><td>2</td></tr></tbody>\n  <tfoot><tr><th>Total</th><td>2</td></tr></tfoot>\n</table>"]},
    "tchr-web-100": {"a": ["Forms collect and submit user input. action specifies the URL that receives the data and method specifies the HTTP method. GET usually puts the parameters in the query string, while POST usually sends the data in the request body.\n<form action=\"/search\" method=\"get\">\n  <label>Search <input name=\"q\"></label><button>Search</button>\n</form>"]},
    "tchr-web-101": {"a": ["The type attribute decides how the input control behaves: text for plain text, password masks characters, email checks the address format, number for numeric values, date for picking a date, radio for choosing one option in a group with the same name, checkbox for several options, file for uploading a file, submit to submit the form and reset to reset it.\n<input type=\"email\" name=\"mail\" required>\n<input type=\"number\" name=\"qty\" min=\"1\">\n<input type=\"date\" name=\"day\">\n<input type=\"radio\" name=\"size\" value=\"S\">S\n<input type=\"radio\" name=\"size\" value=\"M\">M\n<input type=\"checkbox\" name=\"gift\">Gift"]},
    "tchr-web-102": {"a": ["The box model goes from the inside out: content, padding, border and margin. With the default content-box, a content box 100px wide with 10px of padding and a 2px border on each side has a border-box width of 100 + 2*10 + 2*2 = 124px; adding 5px of margin on each side makes the total space 134px. margin pushes other elements away, border is the edge drawn around the padding, and padding is the space between the content and the border."]},
    "tchr-web-103": {"a": ["Selectors decide which elements a rule applies to. An id selector should match only one element in a document, a class can be reused by many elements, and an element selector matches by tag name.\n#menu { color: navy; }\n.box  { padding: 8px; }\np     { line-height: 1.5; }"]},
    "tchr-web-104": {"a": ["== converts the operands before comparing when their types differ, while === does not convert. The string '5' is loosely equal to the number 5 but not strictly equal.\n'5' == 5    // true\n'5' === 5   // false"]},
    "tchr-web-105": {"a": ["Functions are reusable blocks of code. Parameters receive the inputs and return passes the result back to the caller. The function below assumes that both parameters are numbers.\nfunction add(a, b) { return a + b; }\nconsole.log(add(2, 3));  // 5"]},
    "tchr-web-106": {"a": ["var has function scope and may be redeclared in the same function. let and const have block scope, and accessing them before their declaration throws an error. let can be reassigned; const must be initialised at declaration and cannot be rebound, but the contents of an object it references can still be changed.\nlet count = 1;\ncount += 1;\nconst user = { name: 'Li' };\nuser.name = 'Wu';"]},
    "tchr-web-107": {"a": ["The DOM (Document Object Model) represents a web page as a tree of nodes. The element is found by its id and its text is replaced through textContent.\n<p id=\"status\">Waiting</p>\n<script>\ndocument.getElementById('status').textContent = 'Ready';\n</script>"]},
    "tchr-web-108": {"a": ["HTML defines the content and structure, CSS controls the visual style and layout, JavaScript implements the interaction logic, and jQuery is a library that simplifies common JavaScript tasks. For example, HTML places a button, CSS sets its colour, JavaScript reacts to the click, and jQuery can toggle a panel with $('#panel').toggle()."]},
}
