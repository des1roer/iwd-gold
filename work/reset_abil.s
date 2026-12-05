00000000007c2028 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)>:
  7c2028: a9ba6ffc     	stp	x28, x27, [sp, #-0x60]!
  7c202c: a90167fa     	stp	x26, x25, [sp, #0x10]
  7c2030: a9025ff8     	stp	x24, x23, [sp, #0x20]
  7c2034: a90357f6     	stp	x22, x21, [sp, #0x30]
  7c2038: a9044ff4     	stp	x20, x19, [sp, #0x40]
  7c203c: a9057bfd     	stp	x29, x30, [sp, #0x50]
  7c2040: 910143fd     	add	x29, sp, #0x50
  7c2044: d13583ff     	sub	sp, sp, #0xd60
  7c2048: d53bd048     	mrs	x8, TPIDR_EL0
  7c204c: f90007e8     	str	x8, [sp, #0x8]
  7c2050: f9401508     	ldr	x8, [x8, #0x28]
  7c2054: 52896a09     	mov	w9, #0x4b50             // =19280
  7c2058: aa0103f3     	mov	x19, x1
  7c205c: aa0003f5     	mov	x21, x0
  7c2060: 8b090020     	add	x0, x1, x9
  7c2064: f81a03a8     	stur	x8, [x29, #-0x60]
  7c2068: f9000be0     	str	x0, [sp, #0x10]
  7c206c: 340003e2     	cbz	w2, 0x7c20e8 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0xc0>
  7c2070: b9077abf     	str	wzr, [x21, #0x778]
  7c2074: 911e4674     	add	x20, x19, #0x791
  7c2078: 391e467f     	strb	wzr, [x19, #0x791]
  7c207c: 3900029f     	strb	wzr, [x20]
  7c2080: 94109ddc     	bl	0xbe97f0 <_ZNK13CAIObjectType8GetClassEv@plt>
  7c2084: 12001c08     	and	w8, w0, #0xff
  7c2088: 7100491f     	cmp	w8, #0x12
  7c208c: 54000508     	b.hi	0x7c212c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x104>
  7c2090: 52800029     	mov	w9, #0x1                // =1
  7c2094: 1ac82128     	lsl	w8, w9, w8
  7c2098: 5282f889     	mov	w9, #0x17c4             // =6084
  7c209c: 72a000e9     	movk	w9, #0x7, lsl #16
  7c20a0: 6a09011f     	tst	w8, w9
  7c20a4: 54000440     	b.eq	0x7c212c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x104>
  7c20a8: 52896b48     	mov	w8, #0x4b5a             // =19290
  7c20ac: 38686a68     	ldrb	w8, [x19, x8]
  7c20b0: 7100151f     	cmp	w8, #0x5
  7c20b4: 540003c0     	b.eq	0x7c212c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x104>
  7c20b8: 94109cce     	bl	0xbe93f0 <rand@plt>
  7c20bc: 5290a3e8     	mov	w8, #0x851f             // =34079
  7c20c0: 72aa3d68     	movk	w8, #0x51eb, lsl #16
  7c20c4: 9b287c08     	smull	x8, w0, w8
  7c20c8: d37ffd09     	lsr	x9, x8, #63
  7c20cc: d365fd08     	lsr	x8, x8, #37
  7c20d0: 0b090108     	add	w8, w8, w9
  7c20d4: 52800c89     	mov	w9, #0x64               // =100
  7c20d8: 1b098108     	msub	w8, w8, w9, w0
  7c20dc: 11000508     	add	w8, w8, #0x1
  7c20e0: 39000288     	strb	w8, [x20]
  7c20e4: 14000012     	b	0x7c212c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x104>
  7c20e8: 395e4268     	ldrb	w8, [x19, #0x790]
  7c20ec: 395e5269     	ldrb	w9, [x19, #0x794]
  7c20f0: 395e566a     	ldrb	w10, [x19, #0x795]
  7c20f4: 395e4a6b     	ldrb	w11, [x19, #0x792]
  7c20f8: 395e4e6c     	ldrb	w12, [x19, #0x793]
  7c20fc: 395e5a6d     	ldrb	w13, [x19, #0x796]
  7c2100: 0b080128     	add	w8, w9, w8
  7c2104: 0b0a0108     	add	w8, w8, w10
  7c2108: b9477aa9     	ldr	w9, [x21, #0x778]
  7c210c: 0b0b0108     	add	w8, w8, w11
  7c2110: 0b0c0108     	add	w8, w8, w12
  7c2114: 0b0d0108     	add	w8, w8, w13
  7c2118: 0b090108     	add	w8, w8, w9
  7c211c: 7101291f     	cmp	w8, #0x4a
  7c2120: 5400164c     	b.gt	0x7c23e8 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x3c0>
  7c2124: 395e4668     	ldrb	w8, [x19, #0x791]
  7c2128: 34001ee8     	cbz	w8, 0x7c2504 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x4dc>
  7c212c: 911e82a9     	add	x9, x21, #0x7a0
  7c2130: f9004fe9     	str	x9, [sp, #0x98]
  7c2134: 911e86a9     	add	x9, x21, #0x7a1
  7c2138: f90047e9     	str	x9, [sp, #0x88]
  7c213c: 911e8aa9     	add	x9, x21, #0x7a2
  7c2140: f9003be9     	str	x9, [sp, #0x70]
  7c2144: 911ea2a9     	add	x9, x21, #0x7a8
  7c2148: f90037e9     	str	x9, [sp, #0x68]
  7c214c: 911e8ea9     	add	x9, x21, #0x7a3
  7c2150: f9002fe9     	str	x9, [sp, #0x58]
  7c2154: 911e4e69     	add	x9, x19, #0x793
  7c2158: f90027e9     	str	x9, [sp, #0x48]
  7c215c: 911e92a9     	add	x9, x21, #0x7a4
  7c2160: f90023e9     	str	x9, [sp, #0x40]
  7c2164: 911eaaa9     	add	x9, x21, #0x7aa
  7c2168: f9001fe9     	str	x9, [sp, #0x38]
  7c216c: 911eaea9     	add	x9, x21, #0x7ab
  7c2170: f90017e9     	str	x9, [sp, #0x28]
  7c2174: f00024d4     	adrp	x20, 0xc5d000
  7c2178: f9479694     	ldr	x20, [x20, #0xf28]
  7c217c: 911e4268     	add	x8, x19, #0x790
  7c2180: 911e9aaa     	add	x10, x21, #0x7a6
  7c2184: 911e526c     	add	x12, x19, #0x794
  7c2188: 911e9eab     	add	x11, x21, #0x7a7
  7c218c: 911e5677     	add	x23, x19, #0x795
  7c2190: 911e4a7c     	add	x28, x19, #0x792
  7c2194: 911ea6ad     	add	x13, x21, #0x7a9
  7c2198: 911e5a76     	add	x22, x19, #0x796
  7c219c: 911e96b9     	add	x25, x21, #0x7a5
  7c21a0: f9004bec     	str	x12, [sp, #0x90]
  7c21a4: a907aff7     	stp	x23, x11, [sp, #0x78]
  7c21a8: f90033fc     	str	x28, [sp, #0x60]
  7c21ac: f9002bed     	str	x13, [sp, #0x50]
  7c21b0: f9001bf9     	str	x25, [sp, #0x30]
  7c21b4: a901abf6     	stp	x22, x10, [sp, #0x18]
  7c21b8: b9077abf     	str	wzr, [x21, #0x778]
  7c21bc: 900024fb     	adrp	x27, 0xc5e000
  7c21c0: 900024f7     	adrp	x23, 0xc5e000
  7c21c4: f9404ff8     	ldr	x24, [sp, #0x98]
  7c21c8: f9400f7b     	ldr	x27, [x27, #0x18]
  7c21cc: f94026f7     	ldr	x23, [x23, #0x48]
  7c21d0: aa0a03f9     	mov	x25, x10
  7c21d4: aa1503e0     	mov	x0, x21
  7c21d8: aa1303e1     	mov	x1, x19
  7c21dc: aa1403e2     	mov	x2, x20
  7c21e0: aa1b03e3     	mov	x3, x27
  7c21e4: aa1703e4     	mov	x4, x23
  7c21e8: aa0803e5     	mov	x5, x8
  7c21ec: aa1803e6     	mov	x6, x24
  7c21f0: aa1903e7     	mov	x7, x25
  7c21f4: aa0803fa     	mov	x26, x8
  7c21f8: 9410c092     	bl	0xbf2440 <_ZN17CScreenCreateChar12ResetAbilityEP11CGameSpriteRK7CStringS4_S4_RhS5_S5_@plt>
  7c21fc: aa1a03e8     	mov	x8, x26
  7c2200: 34fffea0     	cbz	w0, 0x7c21d4 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x1ac>
  7c2204: 39400108     	ldrb	w8, [x8]
  7c2208: f00024d7     	adrp	x23, 0xc5d000
  7c220c: 900024fc     	adrp	x28, 0xc5e000
  7c2210: 900024f9     	adrp	x25, 0xc5e000
  7c2214: b900afe8     	str	w8, [sp, #0xac]
  7c2218: a948e3f4     	ldp	x20, x24, [sp, #0x88]
  7c221c: f94043fb     	ldr	x27, [sp, #0x80]
  7c2220: f9479af7     	ldr	x23, [x23, #0xf30]
  7c2224: f940139c     	ldr	x28, [x28, #0x20]
  7c2228: f9402b39     	ldr	x25, [x25, #0x50]
  7c222c: aa1503e0     	mov	x0, x21
  7c2230: aa1303e1     	mov	x1, x19
  7c2234: aa1703e2     	mov	x2, x23
  7c2238: aa1c03e3     	mov	x3, x28
  7c223c: aa1903e4     	mov	x4, x25
  7c2240: aa1803e5     	mov	x5, x24
  7c2244: aa1403e6     	mov	x6, x20
  7c2248: aa1b03e7     	mov	x7, x27
  7c224c: 9410c07d     	bl	0xbf2440 <_ZN17CScreenCreateChar12ResetAbilityEP11CGameSpriteRK7CStringS4_S4_RhS5_S5_@plt>
  7c2250: 34fffee0     	cbz	w0, 0x7c222c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x204>
  7c2254: 39400308     	ldrb	w8, [x24]
  7c2258: f00024d9     	adrp	x25, 0xc5d000
  7c225c: 900024f8     	adrp	x24, 0xc5e000
  7c2260: 900024fb     	adrp	x27, 0xc5e000
  7c2264: b900a3e8     	str	w8, [sp, #0xa0]
  7c2268: a94723f4     	ldp	x20, x8, [sp, #0x70]
  7c226c: f94037fc     	ldr	x28, [sp, #0x68]
  7c2270: f9479f39     	ldr	x25, [x25, #0xf38]
  7c2274: f9401718     	ldr	x24, [x24, #0x28]
  7c2278: f9402f7b     	ldr	x27, [x27, #0x58]
  7c227c: aa1503e0     	mov	x0, x21
  7c2280: aa1303e1     	mov	x1, x19
  7c2284: aa1903e2     	mov	x2, x25
  7c2288: aa1803e3     	mov	x3, x24
  7c228c: aa1b03e4     	mov	x4, x27
  7c2290: aa0803e5     	mov	x5, x8
  7c2294: aa1403e6     	mov	x6, x20
  7c2298: aa1c03e7     	mov	x7, x28
  7c229c: aa0803f7     	mov	x23, x8
  7c22a0: 9410c068     	bl	0xbf2440 <_ZN17CScreenCreateChar12ResetAbilityEP11CGameSpriteRK7CStringS4_S4_RhS5_S5_@plt>
  7c22a4: aa1703e8     	mov	x8, x23
  7c22a8: 34fffea0     	cbz	w0, 0x7c227c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x254>
  7c22ac: 39400108     	ldrb	w8, [x8]
  7c22b0: f00024d6     	adrp	x22, 0xc5d000
  7c22b4: 900024f8     	adrp	x24, 0xc5e000
  7c22b8: 900024fb     	adrp	x27, 0xc5e000
  7c22bc: b900a7e8     	str	w8, [sp, #0xa4]
  7c22c0: a945f3f4     	ldp	x20, x28, [sp, #0x58]
  7c22c4: f9402bf9     	ldr	x25, [sp, #0x50]
  7c22c8: f947a2d6     	ldr	x22, [x22, #0xf40]
  7c22cc: f9401b18     	ldr	x24, [x24, #0x30]
  7c22d0: f940337b     	ldr	x27, [x27, #0x60]
  7c22d4: aa1503e0     	mov	x0, x21
  7c22d8: aa1303e1     	mov	x1, x19
  7c22dc: aa1603e2     	mov	x2, x22
  7c22e0: aa1803e3     	mov	x3, x24
  7c22e4: aa1b03e4     	mov	x4, x27
  7c22e8: aa1c03e5     	mov	x5, x28
  7c22ec: aa1403e6     	mov	x6, x20
  7c22f0: aa1903e7     	mov	x7, x25
  7c22f4: 9410c053     	bl	0xbf2440 <_ZN17CScreenCreateChar12ResetAbilityEP11CGameSpriteRK7CStringS4_S4_RhS5_S5_@plt>
  7c22f8: 34fffee0     	cbz	w0, 0x7c22d4 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x2ac>
  7c22fc: 39400388     	ldrb	w8, [x28]
  7c2300: b940a3e9     	ldr	w9, [sp, #0xa0]
  7c2304: f00024db     	adrp	x27, 0xc5d000
  7c2308: 900024f8     	adrp	x24, 0xc5e000
  7c230c: b900abe8     	str	w8, [sp, #0xa8]
  7c2310: b940afe8     	ldr	w8, [sp, #0xac]
  7c2314: 900024fc     	adrp	x28, 0xc5e000
  7c2318: a94467f4     	ldp	x20, x25, [sp, #0x40]
  7c231c: f9401ff6     	ldr	x22, [sp, #0x38]
  7c2320: 0b080128     	add	w8, w9, w8
  7c2324: b900a3e8     	str	w8, [sp, #0xa0]
  7c2328: f947a77b     	ldr	x27, [x27, #0xf48]
  7c232c: f9401f18     	ldr	x24, [x24, #0x38]
  7c2330: f940379c     	ldr	x28, [x28, #0x68]
  7c2334: aa1503e0     	mov	x0, x21
  7c2338: aa1303e1     	mov	x1, x19
  7c233c: aa1b03e2     	mov	x2, x27
  7c2340: aa1803e3     	mov	x3, x24
  7c2344: aa1c03e4     	mov	x4, x28
  7c2348: aa1903e5     	mov	x5, x25
  7c234c: aa1403e6     	mov	x6, x20
  7c2350: aa1603e7     	mov	x7, x22
  7c2354: 9410c03b     	bl	0xbf2440 <_ZN17CScreenCreateChar12ResetAbilityEP11CGameSpriteRK7CStringS4_S4_RhS5_S5_@plt>
  7c2358: 34fffee0     	cbz	w0, 0x7c2334 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x30c>
  7c235c: 39400328     	ldrb	w8, [x25]
  7c2360: f00024d8     	adrp	x24, 0xc5d000
  7c2364: 900024fb     	adrp	x27, 0xc5e000
  7c2368: 900024fc     	adrp	x28, 0xc5e000
  7c236c: b900afe8     	str	w8, [sp, #0xac]
  7c2370: 295423e9     	ldp	w9, w8, [sp, #0xa0]
  7c2374: a942e7f4     	ldp	x20, x25, [sp, #0x28]
  7c2378: 0b080128     	add	w8, w9, w8
  7c237c: b900a7e8     	str	w8, [sp, #0xa4]
  7c2380: f947ab18     	ldr	x24, [x24, #0xf50]
  7c2384: f940237b     	ldr	x27, [x27, #0x40]
  7c2388: f9403b9c     	ldr	x28, [x28, #0x70]
  7c238c: f9400ff6     	ldr	x22, [sp, #0x18]
  7c2390: aa1503e0     	mov	x0, x21
  7c2394: aa1303e1     	mov	x1, x19
  7c2398: aa1803e2     	mov	x2, x24
  7c239c: aa1b03e3     	mov	x3, x27
  7c23a0: aa1c03e4     	mov	x4, x28
  7c23a4: aa1603e5     	mov	x5, x22
  7c23a8: aa1903e6     	mov	x6, x25
  7c23ac: aa1403e7     	mov	x7, x20
  7c23b0: 9410c024     	bl	0xbf2440 <_ZN17CScreenCreateChar12ResetAbilityEP11CGameSpriteRK7CStringS4_S4_RhS5_S5_@plt>
  7c23b4: 34fffee0     	cbz	w0, 0x7c2390 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x368>
  7c23b8: 2954a7ea     	ldp	w10, w9, [sp, #0xa4]
  7c23bc: 394002c8     	ldrb	w8, [x22]
  7c23c0: f00024d4     	adrp	x20, 0xc5d000
  7c23c4: 0b090149     	add	w9, w10, w9
  7c23c8: b940afea     	ldr	w10, [sp, #0xac]
  7c23cc: f9479694     	ldr	x20, [x20, #0xf28]
  7c23d0: 0b0a0129     	add	w9, w9, w10
  7c23d4: f94013ea     	ldr	x10, [sp, #0x20]
  7c23d8: 0b080128     	add	w8, w9, w8
  7c23dc: 71012d1f     	cmp	w8, #0x4b
  7c23e0: aa1a03e8     	mov	x8, x26
  7c23e4: 54ffeea3     	b.lo	0x7c21b8 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x190>
  7c23e8: f9400bf4     	ldr	x20, [sp, #0x10]
  7c23ec: 52800021     	mov	w1, #0x1                // =1
  7c23f0: 52800022     	mov	w2, #0x1                // =1
  7c23f4: aa1403e0     	mov	x0, x20
  7c23f8: 9410a316     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c23fc: 35000160     	cbnz	w0, 0x7c2428 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x400>
  7c2400: 52800261     	mov	w1, #0x13               // =19
  7c2404: 52800022     	mov	w2, #0x1                // =1
  7c2408: aa1403e0     	mov	x0, x20
  7c240c: 9410a311     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c2410: 350000c0     	cbnz	w0, 0x7c2428 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x400>
  7c2414: 528000a1     	mov	w1, #0x5                // =5
  7c2418: 52800022     	mov	w2, #0x1                // =1
  7c241c: aa1403e0     	mov	x0, x20
  7c2420: 9410a30c     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c2424: 34000060     	cbz	w0, 0x7c2430 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x408>
  7c2428: aa1303e0     	mov	x0, x19
  7c242c: 9410be7d     	bl	0xbf1e20 <_ZN11CGameSprite19RemoveAllSpellsMageEv@plt>
  7c2430: 52800061     	mov	w1, #0x3                // =3
  7c2434: 52800022     	mov	w2, #0x1                // =1
  7c2438: aa1403e0     	mov	x0, x20
  7c243c: 9410a305     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c2440: 350002a0     	cbnz	w0, 0x7c2494 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x46c>
  7c2444: 52800161     	mov	w1, #0xb                // =11
  7c2448: 52800022     	mov	w2, #0x1                // =1
  7c244c: aa1403e0     	mov	x0, x20
  7c2450: 9410a300     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c2454: 35000200     	cbnz	w0, 0x7c2494 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x46c>
  7c2458: 52800181     	mov	w1, #0xc                // =12
  7c245c: 52800022     	mov	w2, #0x1                // =1
  7c2460: aa1403e0     	mov	x0, x20
  7c2464: 9410a2fb     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c2468: 35000160     	cbnz	w0, 0x7c2494 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x46c>
  7c246c: 528000c1     	mov	w1, #0x6                // =6
  7c2470: 52800022     	mov	w2, #0x1                // =1
  7c2474: aa1403e0     	mov	x0, x20
  7c2478: 9410a2f6     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c247c: 350000c0     	cbnz	w0, 0x7c2494 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x46c>
  7c2480: 528002a1     	mov	w1, #0x15               // =21
  7c2484: 52800022     	mov	w2, #0x1                // =1
  7c2488: aa1403e0     	mov	x0, x20
  7c248c: 9410a2f1     	bl	0xbeb050 <_ZNK13CAIObjectType16IsUsableSubClassEhi@plt>
  7c2490: 34000060     	cbz	w0, 0x7c249c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x474>
  7c2494: aa1303e0     	mov	x0, x19
  7c2498: 9410be66     	bl	0xbf1e30 <_ZN11CGameSprite21RemoveAllSpellsPriestEv@plt>
  7c249c: 9102c3e0     	add	x0, sp, #0xb0
  7c24a0: 9410a84c     	bl	0xbec5d0 <_ZN13CDerivedStatsC1Ev@plt>
  7c24a4: 52822408     	mov	w8, #0x1120             // =4384
  7c24a8: 8b080261     	add	x1, x19, x8
  7c24ac: 9102c3e0     	add	x0, sp, #0xb0
  7c24b0: 9410a84c     	bl	0xbec5e0 <_ZN13CDerivedStatsaSERKS_@plt>
  7c24b4: b80f63ff     	stur	wzr, [sp, #0xf6]
  7c24b8: 7901f7ff     	strh	wzr, [sp, #0xfa]
  7c24bc: 9102c3e1     	add	x1, sp, #0xb0
  7c24c0: aa1303e0     	mov	x0, x19
  7c24c4: 9410be5f     	bl	0xbf1e40 <_ZN11CGameSprite25RemoveNewSpecialAbilitiesER13CDerivedStats@plt>
  7c24c8: 9102c3e0     	add	x0, sp, #0xb0
  7c24cc: 9410a855     	bl	0xbec620 <_ZN13CDerivedStatsD2Ev@plt>
  7c24d0: f94007e8     	ldr	x8, [sp, #0x8]
  7c24d4: f9401508     	ldr	x8, [x8, #0x28]
  7c24d8: f85a03a9     	ldur	x9, [x29, #-0x60]
  7c24dc: eb09011f     	cmp	x8, x9
  7c24e0: 54000181     	b.ne	0x7c2510 <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x4e8>
  7c24e4: 913583ff     	add	sp, sp, #0xd60
  7c24e8: a9457bfd     	ldp	x29, x30, [sp, #0x50]
  7c24ec: a9444ff4     	ldp	x20, x19, [sp, #0x40]
  7c24f0: a94357f6     	ldp	x22, x21, [sp, #0x30]
  7c24f4: a9425ff8     	ldp	x24, x23, [sp, #0x20]
  7c24f8: a94167fa     	ldp	x26, x25, [sp, #0x10]
  7c24fc: a8c66ffc     	ldp	x28, x27, [sp], #0x60
  7c2500: d65f03c0     	ret
  7c2504: f9400be0     	ldr	x0, [sp, #0x10]
  7c2508: 911e4674     	add	x20, x19, #0x791
  7c250c: 17fffedc     	b	0x7c207c <CScreenCreateChar::ResetAbilities(CGameSprite*, int)+0x54>
  7c2510: 94108e50     	bl	0xbe5e50 <__stack_chk_fail@plt>
  7c2514: aa0003f3     	mov	x19, x0
  7c2518: 9102c3e0     	add	x0, sp, #0xb0
  7c251c: 9410a841     	bl	0xbec620 <_ZN13CDerivedStatsD2Ev@plt>
  7c2520: aa1303e0     	mov	x0, x19
  7c2524: 94108745     	bl	0xbe4238 <vp8mt_decode_mb_rows+0x3170>
