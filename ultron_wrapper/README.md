In this config file we are initializing the 3 heavy jobs.
In the loop itself it's repeating the 3 heavy jobs.
And the logger uses it stores the information in a particular format logger is used for when we run after some wheather we got error it store the error information.
In this code it we are using 20 max_workers. For these 20 works the time it take more than 1 and 1/2 min.
In my point of view I need to implement to reduce the time for max workers. For more workers less time to consume.