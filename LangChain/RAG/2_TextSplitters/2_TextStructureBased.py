#Working: It's already known that a paragraph is identified by \n\n, a line by \n, a word by a space and a character by a ''. Recursive character text splitter takes the chunk size and tries to diivde the given text or document into paragraphs, if the paragraphs in the chunks are within the chunk size the chunks are considered to be valid, else the chunks are further splitted into lines. Again the chunks with lines are checked if they have a size withing the chunk size mentioned, if not the chunks are resized into even smaller chunks comprised of single words. For eg the chunk size is 10, then it'q quite possible that we came down to the stage of chunking using words. But it's highly possible that a single word might be just 3 letters or 4 letters long and 2 words can come in the same chunk. Recursive character text splitter also takes care of that, after making the chunks comprised of just words, it may merge two or more chunks if thy lie withing the chunk size.

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

text = '''
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what's possible beyond our planet.
These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.'''

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 0,
)

chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)
