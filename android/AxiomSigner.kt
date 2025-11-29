import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import java.security.KeyStore
import java.security.Signature
import javax.crypto.KeyGenerator

object AxiomHardware {
    private const val KEY_ALIAS = "AxiomIdentityKey"

    // 1. Generate Key inside Hardware TEE (Cannot be extracted)
    fun generateKey() {
        val keyGenerator = KeyGenerator.getInstance(
            KeyProperties.KEY_ALGORITHM_EC, "AndroidKeyStore"
        )
        val spec = KeyGenParameterSpec.Builder(
            KEY_ALIAS,
            KeyProperties.PURPOSE_SIGN or KeyProperties.PURPOSE_VERIFY
        )
        .setDigests(KeyProperties.DIGEST_SHA256)
        .setIsStrongBoxBacked(true) // <--- THIS ENFORCES HARDWARE CHIP USE
        .build()

        keyGenerator.init(spec)
        keyGenerator.generateKey()
    }

    // 2. Sign Data inside the Chip
    fun signVideoHash(videoHash: ByteArray): ByteArray {
        val ks = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        val entry = ks.getEntry(KEY_ALIAS, null) as KeyStore.PrivateKeyEntry
        
        val signature = Signature.getInstance("SHA256withECDSA")
        signature.initSign(entry.privateKey)
        signature.update(videoHash)
        
        return signature.sign() // Returns the Cryptographic Proof
    }

    // 3. Upload to IPFS (Stub)
    fun uploadToIPFS(videoFile: java.io.File): String {
        // In a real app, use Retrofit/OkHttp to POST to Pinata/IPFS Node
        // val requestBody = RequestBody.create(MediaType.parse("video/mp4"), videoFile)
        // val response = pinataService.upload(requestBody).execute()
        // return response.body().ipfsHash
        
        return "QmHashOfVideoOnIPFS" // Mock CID
    }
}
