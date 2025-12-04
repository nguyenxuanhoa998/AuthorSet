import json

class AuthorSet:
    def __init__(self, sentence):
        self.__authorDict = {}
        self.__book_and_authorDict = {}
        self.__processed_books = set()  
        self._extract_author(sentence)

    def _extract_author(self, sentence):
        by_index = sentence.rfind(" by ")
        in_index = sentence.rfind(" in ")
        if by_index != -1 and in_index != -1 and by_index < in_index:
            book_title = sentence[:by_index].strip()
            author_name = sentence[by_index + 4:in_index].strip()
            year = sentence[in_index + 4:].strip()
            
            if author_name and year:
                unique_key = f"{book_title}|{author_name}|{year}"
                
                if unique_key not in self.__processed_books:
                    self.__processed_books.add(unique_key)   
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

    def feedFromFile(self, filename):
        with open(filename, 'r') as reader:
            for line in reader:
                line = line.strip()  
                if line:  
                    self.feed(line)

    def createJSONFile(self, filename):
        sorted_dict = dict(sorted(self.__authorDict.items(), 
                            key=lambda x: (-x[1], x[0])))
        with open(filename, mode="w", encoding="utf-8") as writer:
            json.dump(sorted_dict, writer, indent=4)


def main():
    aset = AuthorSet("harry potter by rowling in 1997")
    aset.feed("the casual vacancy by rowling in 2012")
    aset.feed("the hobbit by tolkien in 1937")
    aset.feed("the hobbit by tolkien in 1938")
    aset.feed("the hobbit by john in 1937")
    aset.feed("foundation by asimov in 1951")
    aset.feed("foundation by asimov in 1951")


    print(aset.countForAuthor("rowling"))
    print(aset.countForAuthor("tolkien"))
    print(aset.countForAuthor("john"))
    print(aset.countForAuthor("asimov"))

    print(aset.countForSentence("harry potter, the hobbit, foundation"))

    print(aset.mostProductiveAuthor())

    print(aset.topKAuthors(3))
    aset.createJSONFile("authors.json")

if __name__ == "__main__":
    main()