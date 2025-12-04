class AuthorSet:
    def __init__(self, sentence):
        self.__authorDict = {}
        self.__book_and_authorDict = {}
        self._seenSentences = set() 
        self._extract_author(sentence)

    def _extract_author(self, sentence):
        if sentence in self._seenSentences:
            return

        by_index = sentence.rfind(" by ")
        in_index = sentence.rfind(" in ")
        if by_index != -1 and in_index != -1 and by_index < in_index:
            book_title = sentence[:by_index].strip()
            author_name = sentence[by_index + 4:in_index].strip()
            year = sentence[in_index + 4:].strip()
            
            if author_name and year: 
                self._seenSentences.add(sentence)
                self.__authorDict[author_name] = self.__authorDict.get(author_name, 0) + 1
    
                if book_title not in self.__book_and_authorDict:
                    self.__book_and_authorDict[book_title] = author_name

    def feed(self, sentence):
        self._extract_author(sentence)

    def countForAuthor(self, name):
        return self.__authorDict.get(name, 0)

    def countForSentence(self, sentence):
        books = {title.strip() for title in sentence.split(',')}
        authors_set = set()
        
        for book_title in books:
          
            if book_title in self.__book_and_authorDict: 
                author = self.__book_and_authorDict[book_title]
                authors_set.add(author)
        
        total_count = 0
        for author in authors_set:
            total_count += self.countForAuthor(author)
        return total_count

    def mostProductiveAuthor(self):
        if not self.__authorDict:
            return ""
        
        max_count = max(self.__authorDict.values())
        for author, count in self.__authorDict.items():
            if count == max_count:
                return author

    def topKAuthors(self, k):
        if k <= 0 or not self.__authorDict:
            return []
        
        sorted_authors = sorted(self.__authorDict.items(), 
                            key=lambda x: (-x[1], x[0]))
        return [author for author, count in sorted_authors[:k]]


def main():
    a = AuthorSet("Harry Potter by J.K. Rowling in 1997")
    a.feed("The Hobbit by J.R.R. Tolkien in 1937")
    a.feed("Harry Potter by J.K. Rowling in 1997")   # duplicate, ignored
    a.feed("Fantastic Beasts by J.K. Rowling in 2001")

    print("Count for Rowling:", a.countForAuthor("J.K. Rowling"))
    print("Count for Tolkien:", a.countForAuthor("J.R.R. Tolkien"))
    print("Most productive author:", a.mostProductiveAuthor())
    print("Top 1 author:", a.topKAuthors(1))
    print("Top 2 authors:", a.topKAuthors(2))
    print("Count for sentence with 2 books:",
          a.countForSentence("Harry Potter, The Hobbit"))


if __name__ == '__main__':
    main() 