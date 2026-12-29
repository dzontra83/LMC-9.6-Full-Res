import com.android.apksig.ApkSigner;
import com.android.apksig.ApkVerifier;
import java.io.File;
import java.io.FileInputStream;
import java.security.KeyStore;
import java.security.PrivateKey;
import java.security.cert.X509Certificate;
import java.util.Collections;

/** java Sign test.keystore IN.apk OUT.apk     signs with a key for tests only and checks the result */
public class Sign {
    public static void main(String[] a) throws Exception {
        char[] pw = "probe200".toCharArray(); KeyStore k = KeyStore.getInstance("PKCS12"); try (FileInputStream f = new FileInputStream(a[0])) { k.load(f, pw); }
        ApkSigner.SignerConfig s = new ApkSigner.SignerConfig.Builder("probe", (PrivateKey) k.getKey("probe", pw), Collections.singletonList((X509Certificate) k.getCertificate("probe"))).build();
        new ApkSigner.Builder(Collections.singletonList(s)).setInputApk(new File(a[1])).setOutputApk(new File(a[2])).setMinSdkVersion(30).setV1SigningEnabled(true).setV2SigningEnabled(true).setV3SigningEnabled(true).build().sign();
        ApkVerifier.Result r = new ApkVerifier.Builder(new File(a[2])).setMinCheckedPlatformVersion(30).build().verify(); System.out.println("verified: " + r.isVerified() + ", v2 " + r.isVerifiedUsingV2Scheme() + ", v3 " + r.isVerifiedUsingV3Scheme() + " " + r.getErrors());
    }
}
