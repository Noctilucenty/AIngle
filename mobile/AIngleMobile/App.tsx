import React, {useEffect, useState} from 'react';
import {
  SafeAreaView,
  Text,
  View,
  ActivityIndicator,
  StyleSheet,
  Button,
  Alert,
  Platform,
  PermissionsAndroid,
  Image,
} from 'react-native';
import {launchImageLibrary, Asset} from 'react-native-image-picker';

const BASE_URL = 'http://10.0.2.2:8000'; // Android emulator → PC backend

const App = () => {
  const [status, setStatus] = useState('checking...');
  const [uploading, setUploading] = useState(false);
  const [preview, setPreview] = useState<string | null>(null);
  const [lastFile, setLastFile] = useState<string | null>(null);

  // ✅ Check backend on mount
  useEffect(() => {
    const fetchStatus = async () => {
      try {
        const response = await fetch(`${BASE_URL}/health`);
        const json = await response.json();
        setStatus(json.status || 'unknown');
      } catch (error: any) {
        setStatus('error: ' + (error.message ?? 'failed'));
      }
    };
    fetchStatus();
  }, []);

  // ✅ Request permission (Android only)
  const requestGalleryPermission = async () => {
    if (Platform.OS !== 'android') return true;
    const sdk = Number(Platform.constants?.Release) || 33;
    const perm =
      sdk >= 13
        ? PermissionsAndroid.PERMISSIONS.READ_MEDIA_IMAGES
        : PermissionsAndroid.PERMISSIONS.READ_EXTERNAL_STORAGE;

    const has = await PermissionsAndroid.check(perm);
    if (has) return true;

    const res = await PermissionsAndroid.request(perm);
    return res === PermissionsAndroid.RESULTS.GRANTED;
  };

  // ✅ Pick and upload image
  const pickAndUpload = async () => {
    const granted = await requestGalleryPermission();
    if (!granted) {
      Alert.alert('Permission required', 'Please allow photo access.');
      return;
    }

    const sel = await launchImageLibrary({mediaType: 'photo', selectionLimit: 1});
    if (sel.didCancel) return;

    const asset: Asset | undefined = sel.assets?.[0];
    if (!asset?.uri) return;

    setPreview(asset.uri);
    setStatus('Uploading...');
    setUploading(true);

    const form = new FormData();
    form.append('file', {
      uri: asset.uri,
      name: asset.fileName ?? `photo_${Date.now()}.jpg`,
      type: asset.type ?? 'image/jpeg',
    } as any);

    try {
      const res = await fetch(`${BASE_URL}/upload`, {
        method: 'POST',
        body: form, // ⚠️ Don't set Content-Type manually
      });

      const text = await res.text();
      if (!res.ok) throw new Error(`${res.status}: ${text}`);
      const json = JSON.parse(text);

      setLastFile(json.filename);
      setStatus(`Uploaded ✅ ${json.filename}`);
    } catch (e: any) {
      setStatus(`Upload failed: ${e?.message ?? 'unknown'}`);
      console.log('Upload error:', e);
    } finally {
      setUploading(false);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.card}>
        <Text style={styles.title}>AIngle Backend</Text>
        <Text style={styles.status}>{status}</Text>
        {status.startsWith('checking') && <ActivityIndicator />}

        <View style={{marginTop: 20, width: 200}}>
          <Button title="Pick Photo & Upload" onPress={pickAndUpload} disabled={uploading} />
        </View>

        {preview && (
          <Image
            source={{uri: preview}}
            style={{width: 200, height: 200, marginTop: 20, borderRadius: 10}}
            resizeMode="cover"
          />
        )}

        {lastFile && (
          <Text style={{color: '#9ef', marginTop: 10}}>Saved as: {lastFile}</Text>
        )}
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#111',
  },
  card: {
    padding: 24,
    alignItems: 'center',
  },
  title: {
    color: '#9ef',
    fontSize: 18,
    marginBottom: 8,
  },
  status: {
    color: '#fff',
    fontSize: 20,
    textAlign: 'center',
    marginBottom: 10,
  },
});

export default App;
