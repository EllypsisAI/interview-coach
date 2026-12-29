# Vector databases

Source: [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo). Times in brackets.

## Key points

- A vector is a list of numbers that can stand for a complex item such as a text, an image or a document. [1:53]
- The main use is similarity search, which means finding items that are related to each other, as in recommendation engines. [4:25]
- Vector databases are flexible, because they can hold representations of documents, images, text and speech. [5:08]
- They can scale to millions or billions of vectors that can be compared with each other. [5:54]
- They are fast, because the vectors are indexed and everything is in number form. [6:36]
- A company can use several types of database together, so a vector database does not have to replace the others. [7:18]
- Outside the video: an embedding is the vector for one item, not a collection of vectors, and a separate model has to create it before the item can be stored and compared. [2:38]

## Common mistakes

- **Wrong:** A vector database searches for exact word matches. **Right:** It compares vectors to find the items that are most similar. [4:25]
- **Wrong:** A vector database replaces the company's SQL database. **Right:** The video recommends mixing database types, each used for what it does well. [7:18]
- **Wrong:** Vector databases only work with text. **Right:** Images, speech and documents can also be represented as numbers and compared. [5:08]
