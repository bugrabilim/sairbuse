export const SITE = {
  // Kuruluş yılı (sahibinin kararı, 22 Kasım 2026): Hakkında, JSON-LD foundingDate ve llms.txt
  kurulus: '2008',
  /** Yönlendirme yapılmayan asıl adres (canonical, sitemap, Umami data-domains) */
  alan: 'duygularinpesinde.bumba.tr',
  /** istatistik.bumba.tr'deki site kimliği (Bumba Genel Standartlar §9) */
  umami: '3cc5cb50-4663-4436-b371-92cc3feb723b',
  /** Bumba ortak e-posta listesindeki anahtar (§6) */
  liste: 'duygularin-pesinde',
  ad: 'Duyguların Peşinde',
  /** İngilizce sayfalardaki ad (sahibinin kararı, 4 Aralık 2026; Standartlar 5.59 "Sabit bilgiler"). Alan adı değişmez. */
  adEn: 'In Pursuit of Emotions',
  /** Şiirlerin imzası. Değiştirmek için tek yer burası. */
  sair: 'Eylül Bitse',
  aciklama:
    'Bir şiir kitabı olacaktı, basılamadı. 2008–2021 arasında İstanbul’un vapurlarında, adalarında, sokaklarında yazılmış şiirler; duygu, yer ve zaman üzerinden okunmak için.',
};

/** Sayfanın dilindeki site adı: Türkçede "Duyguların Peşinde", İngilizcede "In Pursuit of Emotions". Yalnız web sitesi:
 *  telefon uygulamasının adı her dilde "Duyguların Peşinde" kalır (sahibinin kararı, 5 Aralık 2026). */
export const siteAdi = (dil: 'tr' | 'en') => (dil === 'en' && import.meta.env.PUBLIC_UYGULAMA !== '1' ? SITE.adEn : SITE.ad);
