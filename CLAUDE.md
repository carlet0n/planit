# Description
- This is an application to help plan back yard gardens, patios, hardscapes and landscaping. This will initially be a web application. This project should always follow best practices geared toward scalability, information security and lowest possible cost to run.

# Imperatives - login will be implemented at a later date
- This project must collect as little PII data as possible while facilitating ease of use for the user. There should be a way to store layouts and plans without creating an email login.

# Visual Design
- This project should default to a darkmode, lightweight layout. The darkmode of docs.birdeye.so/reference/get-defi-multi_price are a good reference of how I would like the frontend text to look, especially the text in the "Response" box.
- The interface to plan out space should take mouse input
- The display should be as clutter free as possible

# Program Functionality
- The program should be a top down "builder" tool.
- Given a set of dimensions for a space a top down view should be created, divided into a grid
- Users can select "surfaces" (yard, deck, patio, garden etc) and place them in the space
- Users can then select items from a toolbar to place (plants, trees, grill etc) and scale when appropriate (hedgerows, grass, walkway etc)
- There will be a database that contains information on plants, trees, grasses etc and what grows well together, in what zones, sun/shade etc


# Program Architechture
- This program should be written in Python on the backend and have a very lightweight frontend of javascript + svelte