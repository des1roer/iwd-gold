import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.zip.*;

public class BuildApk {
    public static void main(String[] args) throws Exception {
        String src = args[0], dst = args[1], inner = args[2];
        byte[] buf = new byte[1 << 20];
        try (ZipFile zin = new ZipFile(src);
             ZipOutputStream zout = new ZipOutputStream(new BufferedOutputStream(new FileOutputStream(dst), 1 << 20))) {
            for (ZipEntry e : Collections.list(zin.entries())) {
                String n = e.getName();
                if (n.equals("assets/o") || n.matches("META-INF/[^/]+\\.(SF|RSA|DSA|EC|MF)")) continue;
                ZipEntry ne = new ZipEntry(n);
                ne.setTime(e.getTime());
                ne.setMethod(e.getMethod());
                if (e.getMethod() == ZipEntry.STORED) {
                    ne.setSize(e.getSize());
                    ne.setCompressedSize(e.getSize());
                    ne.setCrc(e.getCrc());
                }
                zout.putNextEntry(ne);
                try (InputStream in = zin.getInputStream(e)) { in.transferTo(zout); }
                zout.closeEntry();
            }
            ZipEntry o = new ZipEntry("assets/o");
            o.setMethod(ZipEntry.DEFLATED);
            zout.setLevel(1);
            zout.putNextEntry(o);
            try (InputStream in = new BufferedInputStream(Files.newInputStream(Paths.get(inner)), 1 << 20)) {
                int r;
                while ((r = in.read(buf)) > 0) zout.write(buf, 0, r);
            }
            zout.closeEntry();
        }
        System.out.println("written " + new File(dst).length());
    }
}
