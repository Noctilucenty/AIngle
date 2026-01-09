# AIngle - Frequently Asked Questions

**Last Updated**: October 28, 2025

---

## General Questions

### Q: What is AIngle?

**A**: AIngle is an AI-powered mobile app that helps anyone take professional-looking photos by providing real-time AR guidance. You show the app a reference photo you like, and it guides you to recreate the same composition, pose, and framing.

---

### Q: Who is AIngle for?

**A**: AIngle is for:
- **Casual photographers** who want better photos but lack technical skills
- **Social media enthusiasts** recreating trending photo styles
- **Amateur models/influencers** who don't have a professional photographer
- **Friends helping friends** take great photos at events
- **Anyone** who's ever said "I wish I could take photos like that!"

---

### Q: What makes AIngle different from other camera apps?

**A**: Unlike filters or editing apps that work *after* you take a photo, AIngle guides you *while* taking the photo using:
1. **AI analysis** of reference photos to understand composition
2. **AR overlays** showing you exactly where to position subjects and camera
3. **Real-time feedback** to know when you've matched the composition

It's like having a professional photographer coaching you live!

---

## Technical Questions

### Q: What phones are supported?

**A**: 
- **iOS**: iPhone XS and newer (iOS 15+) with ARKit support
- **Android**: ARCore-compatible devices (most flagship phones from 2018+)

You can check ARCore compatibility at: https://developers.google.com/ar/devices

---

### Q: How accurate is the pose detection?

**A**: 
We use Google's MediaPipe Pose model which provides:
- **33 body keypoints** (face, torso, arms, legs)
- **95%+ accuracy** on visible body parts in good lighting
- **Real-time performance** at 30 FPS on modern phones

Accuracy decreases in:
- Very low lighting
- Heavy occlusion (parts hidden)
- Extreme angles
- Very distant subjects

---

### Q: Does AIngle work offline?

**A**: 
- **Photo analysis**: ❌ Requires internet (uses cloud AI for heavy processing)
- **AR guidance**: ✅ Works offline (after reference photo is analyzed)
- **Camera capture**: ✅ Always works offline

**Flow**:
1. Upload reference photo → needs internet
2. Wait for AI analysis → needs internet (~5 seconds)
3. Use AR camera → works offline
4. Take photo → works offline

---

### Q: How much data does AIngle use?

**A**:
- **Photo upload**: ~2-10 MB per photo (depends on resolution)
- **Analysis download**: ~50-200 KB (metadata only)
- **Total per reference photo**: ~2-10 MB

**Recommendation**: Upload reference photos on Wi-Fi, then use AR guidance anywhere.

---

### Q: Does it drain my battery quickly?

**A**: 
AR and AI are power-intensive, but we've optimized:
- **Typical usage**: ~8-12% battery per 15 minutes of AR guidance
- **Background**: Minimal drain (AR pauses when app is inactive)

**Tips to save battery**:
- Close other apps
- Reduce screen brightness
- Use Low Power Mode if needed (AR will still work)

---

## Privacy & Security

### Q: What happens to my photos?

**A**:
- **Reference photos**: Stored on our servers to provide the service
- **Your captured photos**: ❌ NEVER uploaded (stay on your device)
- **Privacy**: You can delete reference photos anytime

**Data retention**:
- Reference photos: Kept until you delete them
- Analysis results: Kept for faster re-use
- User data: Not shared with third parties

See our full Privacy Policy at: [To be created]

---

### Q: Can other people see my photos?

**A**: 
- **Default**: ❌ All photos are private
- **Optional**: ✅ You can choose to share to community gallery (future feature)

---

### Q: Is my face data stored?

**A**:
We extract **pose keypoints** (x,y coordinates like "nose is at position 0.5, 0.3"), but we do NOT:
- ❌ Store facial recognition data
- ❌ Identify individuals
- ❌ Use photos for model training (without consent)

Keypoints are anonymous coordinates, not identifiable data.

---

## Usage Questions

### Q: What types of photos work best as references?

**A**:
**Best results**:
- ✅ Clear, well-lit photos
- ✅ Single person portraits
- ✅ Full body or upper body visible
- ✅ Simple backgrounds
- ✅ Standard camera angles (not fisheye or ultra-wide)

**May have issues**:
- ⚠️ Group photos (supported in v1.1+)
- ⚠️ Very dark/backlit photos
- ⚠️ Heavy editing or filters
- ⚠️ Extreme poses (upside down, etc.)
- ⚠️ Very artistic/abstract compositions

---

### Q: Can I use photos from Instagram/Pinterest as references?

**A**: 
✅ **Yes!** You can use any photo from your gallery, including screenshots.

**How to**:
1. Screenshot the photo you like
2. Crop to remove UI elements
3. Upload to AIngle

**Note**: AIngle is for personal use. Respect others' copyright if sharing your recreated photos publicly.

---

### Q: How do I get the best results?

**A**:
1. **Choose a clear reference photo** (good lighting, visible subject)
2. **Use similar lighting** to the reference (time of day, indoor/outdoor)
3. **Follow AR guidance closely** (align ghost overlay)
4. **Be patient** - fine-tune position until score is 85%+
5. **Practice!** - you'll get faster with experience

**Pro tips**:
- Use grid overlay to match composition rules
- Pay attention to distance (not just position)
- Match the camera height (stand/sit/crouch as needed)
- Consider background (match if possible)

---

### Q: Can I use AIngle for group photos?

**A**:
- **MVP (v1.0)**: Single person pose matching
- **v1.1+**: Multi-person support (3-4 people)

For groups, you can still use position/framing guidance even without perfect pose matching.

---

### Q: Does it work for landscape/object photography?

**A**:
**v1.0**: Optimized for people/portraits  
**Future versions**: 
- Landscape composition guidance
- Object placement for still life
- Architecture/building framing

The core technology (composition analysis) works for any photo type, but MVP focuses on portraits.

---

## Pricing & Business

### Q: How much does AIngle cost?

**A**: 
**MVP Launch Pricing** (subject to change):
- **Free tier**: 
  - 5 reference photo uploads per month
  - Unlimited AR guidance sessions
  - Basic features
- **Premium** ($4.99/month or $39.99/year):
  - Unlimited reference photos
  - Multi-person pose support
  - Advanced composition analysis
  - Priority processing
  - No ads

---

### Q: Is there a free trial?

**A**: 
✅ Yes! Free tier allows 5 reference photos/month forever. No credit card required.

Premium features will have a 7-day free trial.

---

## Technical Support

### Q: The AR overlay is not showing correctly. What should I do?

**A**:
**Troubleshooting steps**:
1. **Ensure good lighting** - AR works best in well-lit environments
2. **Move around slowly** - let AR detect surfaces
3. **Point at the ground first** - help AR establish world tracking
4. **Restart the AR session** - tap the refresh button
5. **Restart the app** - close and reopen
6. **Check device compatibility** - ensure ARKit/ARCore support

---

### Q: Pose detection is not accurate. Why?

**A**:
**Common causes**:
- **Poor lighting** - AI needs to see body clearly
- **Loose clothing** - makes body shape unclear
- **Occlusion** - parts hidden behind objects
- **Extreme angles** - side profiles work less well
- **Distance** - subject too far from camera

**Solutions**:
- Ensure good, even lighting
- Wear fitted clothing for pose reference
- Choose photos with full body visibility
- Use frontal or 3/4 angle photos

---

### Q: The app is slow/laggy. How can I improve performance?

**A**:
1. **Close background apps** - free up RAM
2. **Restart your phone** - fresh start
3. **Update iOS/Android** - latest OS optimizations
4. **Clear app cache** - in app settings
5. **Check device compatibility** - AIngle needs iPhone XS+ or equivalent

If issues persist, report to support@aingle.app (when available).

---

## Development & Contribution

### Q: Is AIngle open source?

**A**: 
**Not initially**, but we plan to:
- Open source core ML models (MIT license)
- Share technical blog posts
- Potentially open source in the future

---

### Q: Can I contribute to AIngle?

**A**:
**Currently**: Building MVP with core team  
**Future**: May open for contributions (beta testing, feedback, code)

**Ways to help now**:
1. Sign up for beta testing (when available)
2. Share feedback and feature requests
3. Spread the word!

---

### Q: What technologies does AIngle use?

**A**:
- **Mobile**: React Native
- **Backend**: Python FastAPI
- **AI**: MediaPipe (pose), MiDaS (depth), PyTorch
- **AR**: ARKit (iOS), ARCore (Android)
- **Cloud**: AWS/GCP

See full details in [TECH_STACK.md](./TECH_STACK.md).

---

## Roadmap

### Q: What features are coming next?

**A**:
**v1.1** (Weeks 17-24):
- Multi-person pose support
- Object placement guidance
- Community photo gallery
- Social sharing
- Advanced composition tips

**v2.0** (Future):
- Video mode for dynamic shots
- AI-generated composition suggestions
- Professional photographer tutorials
- Integration with stock photo sites

See full roadmap in [ROADMAP.md](./ROADMAP.md).

---

### Q: Can I request features?

**A**: 
✅ Absolutely! We'd love to hear your ideas.

**How to request**:
1. Email: feature-requests@aingle.app (when available)
2. GitHub Issues (when repo is public)
3. In-app feedback (post-launch)

Most requested features will be prioritized!

---

## Troubleshooting

### Q: App won't install. What should I do?

**A**:
- **iOS**: Requires iOS 15+ and iPhone XS or newer
- **Android**: Requires Android 9+ and ARCore support
- Check available storage (need ~100MB free)
- Try restarting device and re-downloading

---

### Q: Camera permission denied. How do I fix this?

**A**:

**iOS**:
1. Settings → Privacy → Camera
2. Find "AIngle" and toggle ON

**Android**:
1. Settings → Apps → AIngle → Permissions
2. Enable Camera and Storage

---

### Q: Analysis is taking too long. Is something wrong?

**A**:
**Normal**: 3-10 seconds (depends on photo size and server load)  
**Slow**: 10-30 seconds (high server load or slow internet)  
**Stuck**: 30+ seconds (likely error)

**If stuck**:
1. Check internet connection
2. Try canceling and re-uploading
3. Try a smaller photo (resize before upload)
4. Contact support if persists

---

### Q: I found a bug. How do I report it?

**A**:
**Email**: bugs@aingle.app (when available)  
**Include**:
- Device model and OS version
- Steps to reproduce the bug
- Screenshots/screen recording if possible
- What you expected to happen

We appreciate bug reports and will fix critical issues ASAP!

---

## Business & Legal

### Q: Can I use AIngle for commercial photography?

**A**:
**Free tier**: Personal use only  
**Premium**: Allowed for commercial use (within license terms)

If you're a professional photographer interested in business licensing, contact: business@aingle.app

---

### Q: What is your refund policy?

**A**: 
- **Free tier**: No payment, no refund needed
- **Premium monthly**: Cancel anytime, no refund for current month
- **Premium annual**: 30-day money-back guarantee if not satisfied

---

### Q: Where can I see the Terms of Service and Privacy Policy?

**A**: 
Will be available at:
- https://aingle.app/terms
- https://aingle.app/privacy

(To be created before launch)

---

## Contact & Support

### Q: How can I contact the AIngle team?

**A**:
- **General inquiries**: hello@aingle.app
- **Support**: support@aingle.app
- **Press/Media**: press@aingle.app
- **Partnerships**: partners@aingle.app

*(Email addresses will be set up before launch)*

**Social Media** (to be created):
- Twitter: @AIngleApp
- Instagram: @aingle.app
- Facebook: /AIngleApp

---

### Q: Where can I follow development updates?

**A**:
- **Blog**: blog.aingle.app (to be created)
- **Twitter**: @AIngleApp
- **GitHub**: github.com/aingle (if open sourced)
- **Newsletter**: Sign up at aingle.app

---

## Still have questions?

**Can't find your answer here?**
1. Check the [README.md](./README.md) for technical details
2. Review the [ROADMAP.md](./ROADMAP.md) for feature timeline
3. Read the [TECH_STACK.md](./TECH_STACK.md) for architecture info
4. Email: support@aingle.app (post-launch)

---

**This FAQ will be updated regularly as we receive more questions from users!**

**Last updated**: October 28, 2025  
**Version**: 1.0 (Pre-Launch)

