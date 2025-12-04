class AuthorSet:
    def __init__(self, sentence):
        self.__authorDict = {}
        self._seenSentences = set() 
        self._process_sentence(sentence)

    def _extract_author(self, sentence):
        by_index = sentence.rfind(" by ")
        in_index = sentence.rfind(" in ")
        
        if by_index != -1 and in_index != -1 and by_index < in_index:
            author_name = sentence[by_index + 4:in_index].strip()
            year = sentence[in_index + 4:].strip()
            return author_name, year
        return "", ""
    
    def _process_sentence(self, sentence):
        if sentence in self._seenSentences:
            return

        author_name, year = self._extract_author(sentence)
        
        if author_name and year:
            self._seenSentences.add(sentence)
            self.__authorDict[author_name] = self.__authorDict.get(author_name, 0) + 1

    def feed(self, sentence):
        self._process_sentence(sentence)

    def countForAuthor(self, name):
        return self.__authorDict.get(name, 0)

# def main():
#     pass
#
# if __name__ == "__main__":
#     main()
#
def main():
    aset = AuthorSet("harry potter by rowling in 1997")
    aset.feed("the casual by vacancy in 2012")
    aset.feed("the hobbit by vacancy in 1937")
    aset.feed("the hobbit by tolkien in 1937")

    aset.feed("the hobbit by tolkien in 1937")
    print(aset.countForAuthor("vacancy"))  # 2
    print(aset.countForAuthor("tolkien"))  # 1
    print(aset.countForAuthor("asimov"))   # 0


if __name__ == '__main__':
    main()