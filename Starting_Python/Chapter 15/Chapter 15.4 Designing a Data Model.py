#database design
#is an art form of its own

#building a Data Model:
#Drawing a picture of the data objects for our application and then figuring
# out how to represetn the objects and their relationships
#Basic Rule: Don't pit the same string data in twice - use a relationship instead
#When there is one thing in the 'real world' there should be one copy of
# that thing in the database


#Track | Song Length | Artist | Albumn | Genre | Star Rating | Count
#where to start???
    #Think about the most important thing in the database
        #Track is the most important
            #First Table: Track | Len | star | count
            #Second Table: Albums | Artists
            #Third Table: Genre | Track
