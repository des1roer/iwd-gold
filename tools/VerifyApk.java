import java.io.*;
import java.security.*;
import java.util.*;
import java.util.zip.*;

public class VerifyApk {
    public static void main(String[] args) throws Exception {
        try (ZipFile apk = new ZipFile(args[0])) {
            ZipEntry o = apk.getEntry("assets/o");
            System.out.println("assets/o method=" + o.getMethod() + " size=" + o.getSize() + " csize=" + o.getCompressedSize());
            try (ZipInputStream zin = new ZipInputStream(new BufferedInputStream(apk.getInputStream(o), 1 << 20))) {
                ZipEntry e;
                byte[] buf = new byte[1 << 20];
                while ((e = zin.getNextEntry()) != null) {
                    MessageDigest md = MessageDigest.getInstance("MD5");
                    long n = 0;
                    int r;
                    while ((r = zin.read(buf)) > 0) { md.update(buf, 0, r); n += r; }
                    System.out.printf("%s headerSize=%d read=%d md5=%s%n", e.getName(), e.getSize(), n, HexFormat.of().formatHex(md.digest()));
                }
            }
        }
    }
}
