
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class AdventOfCode2026Day2 {

    private static final String PATTERN = "roygbv";
    private static final String FILE_PATH = "data.txt";
    private static final char START = 'r';

    private static String readData() {

        InputStream inputStream = AdventOfCode2026Day2.class.getClassLoader()
                .getResourceAsStream(FILE_PATH);

        if (inputStream == null) {
            System.out.println("File not found: " + FILE_PATH);
            return null;
        }

        StringBuilder program = new StringBuilder();

        try (BufferedReader reader = new BufferedReader(
                new InputStreamReader(inputStream, StandardCharsets.UTF_8))) {

            String line;

            while ((line = reader.readLine()) != null) {
                program.append(line.trim());
            }

        } catch (IOException e) {
            e.printStackTrace();
            return null;
        }

        return program.toString();
    }

    private static int calculateDistance(
            int pos1,
            int pos2,
            int length) {

        if (pos1 > pos2) {
            return length - pos1 + pos2;
        }

        return pos2 - pos1;
    }

    private static Map<String, Integer> calculateDistanceMap(
            String pattern) {

        Map<String, Integer> distanceMap = new HashMap<>();

        int length = pattern.length();

        for (int i = 0; i < length; i++) {

            for (int j = 0; j < length; j++) {

                if (i == j) {
                    continue;
                }

                String key = "" + pattern.charAt(i) + pattern.charAt(j);

                distanceMap.put(
                        key,
                        calculateDistance(i, j, length));
            }
        }

        return distanceMap;
    }

    private static Map<Character, Integer> countProgramOccurrences(
            String program) {

        Map<Character, Integer> programCountMap = new HashMap<>();

        for (char c : program.toCharArray()) {

            programCountMap.put(
                    c,
                    programCountMap.getOrDefault(c, 0) + 1);
        }

        return programCountMap;
    }

    private static int getLongestUniquePathDistance(
            Map<String, Integer> distanceMap,
            List<Character> pathTaken,
            List<Character> choices,
            int distance) {

        if (choices.isEmpty()) {
            return distance;
        }

        int longestDistance = distance;

        for (int i = 0; i < choices.size(); i++) {

            Character choice = choices.get(i);

            List<Character> newChoices = new ArrayList<>(choices);

            newChoices.remove(i);

            Character lastChoice = pathTaken.get(pathTaken.size() - 1);

            String key = "" + lastChoice + choice;

            int stepDistance = distanceMap.getOrDefault(key, 0);

            int newDistance = distance + stepDistance;

            List<Character> newPathTaken = new ArrayList<>(pathTaken);

            newPathTaken.add(choice);

            int currentDistance = getLongestUniquePathDistance(
                    distanceMap,
                    newPathTaken,
                    newChoices,
                    newDistance);

            longestDistance = Math.max(
                    longestDistance,
                    currentDistance);
        }

        return longestDistance;
    }

    private static int getRepeatingPathDistance(
            char start,
            Map<Character, Integer> programCountMap,
            String pattern) {

        int n = pattern.length();

        int distance = programCountMap.containsKey(start) ? n : 0;

        for (int count : programCountMap.values()) {

            distance += (count - 1) * n;
        }

        return distance;
    }

    public static void main(String[] args) {

        String program = readData();

        if (program == null) {
            System.out.println("Failed to read file: " + FILE_PATH);
            return;
        }

        Map<String, Integer> distanceMap = calculateDistanceMap(PATTERN);

        Map<Character, Integer> programCountMap = countProgramOccurrences(program);

        int d1 = getRepeatingPathDistance(
                START,
                programCountMap,
                PATTERN);

        List<Character> choices = new ArrayList<>(programCountMap.keySet());

        choices.remove(Character.valueOf(START));

        int d2 = getLongestUniquePathDistance(
                distanceMap,
                new ArrayList<>(Arrays.asList(START)),
                choices,
                0);

        System.out.println("Repeating path distance: " + d1);
        System.out.println("Longest unique path distance: " + d2);
        System.out.println("Total distance: " + (d1 + d2));
    }
}
