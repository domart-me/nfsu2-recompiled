package com.nfsu2.androidevolved;

public final class AppLanguageTest {
    private static void expect(String expected, String saved) {
        String actual = AppLanguage.resolve(saved);
        if (!expected.equals(actual)) throw new AssertionError(expected + " != " + actual);
    }

    public static void main(String[] args) {
        expect("en", null);
        expect("de", "de");
        expect("en", "en");
        expect("es", "es");
        expect("en", "German");
        expect("en", "");
    }
}
