package com.example.library;

import java.time.LocalDate;
import java.util.*;
import java.util.stream.Collectors;

/**
 * Keeps track of books and who has them checked out.
 */
public class LibraryService {

    public record Book(String isbn, String title, String author, int year) {}

    public enum Genre { FICTION, SCIENCE, HISTORY, KIDS }

    private static final int MAX_LOANS = 5;
    private final Map<String, Book> catalog = new HashMap<>();
    private final Map<String, List<String>> loans = new HashMap<>();

    public void addBook(Book book) {
        catalog.putIfAbsent(book.isbn(), book);
    }

    public boolean checkOut(String member, String isbn) {
        List<String> current = loans.computeIfAbsent(member, k -> new ArrayList<>());
        if (current.size() >= MAX_LOANS || !catalog.containsKey(isbn)) {
            return false;
        }
        current.add(isbn);
        return true;
    }

    public List<Book> booksBy(String author) {
        return catalog.values().stream()
                .filter(b -> b.author().equalsIgnoreCase(author))
                .sorted(Comparator.comparingInt(Book::year))
                .collect(Collectors.toList());
    }

    public String describe(Genre genre) {
        return switch (genre) {
            case FICTION -> "Stories and novels";
            case SCIENCE -> "How the world works";
            case HISTORY -> "What happened before";
            default -> "Everything else";
        };
    }

    @Override
    public String toString() {
        return String.format("LibraryService[%d books, %d members, as of %s]",
                catalog.size(), loans.size(), LocalDate.now());
    }

    public static void main(String[] args) {
        var library = new LibraryService();
        library.addBook(new Book("978-0", "The Long Trail", "R. Moss", 2019));
        library.addBook(new Book("978-1", "Small Engines", "R. Moss", 2011));

        System.out.println(library.checkOut("sam", "978-0"));
        library.booksBy("r. moss").forEach(System.out::println);
        System.out.println(library);
    }
}
