import java.security.MessageDigest;
import java.util.*;

public class MerkleTree {

    public static String sha256(String input) {
        try {
            MessageDigest md =
                MessageDigest.getInstance("SHA-256");

            byte[] hash =
                md.digest(input.getBytes("UTF-8"));

            StringBuilder sb = new StringBuilder();

            for (byte b : hash)
                sb.append(String.format("%02x", b));

            return sb.toString();

        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }

    public static String getMerkleRoot(List<String> tx) {

        List<String> hashes = new ArrayList<>();

        for (String t : tx)
            hashes.add(sha256(t));

        while (hashes.size() > 1) {

            List<String> newHashes = new ArrayList<>();

            for (int i = 0; i < hashes.size(); i += 2) {

                String left = hashes.get(i);

                String right =
                    (i + 1 < hashes.size())
                    ? hashes.get(i + 1)
                    : left;

                newHashes.add(sha256(left + right));
            }

            hashes = newHashes;
        }

        return hashes.get(0);
    }

    public static void main(String[] args) {

        List<String> tx = Arrays.asList(
            "Alice pays Bob 10 BTC",
            "Bob pays Charlie 5 BTC",
            "Charlie pays David 2 BTC",
            "David pays Emma 1 BTC"
        );

        System.out.println(getMerkleRoot(tx));
    }
}