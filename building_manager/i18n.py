from .helpers import *

def _norm_key(text):
    return text.replace(_ZW, "").replace("ي", "ی").replace("ك", "ک").strip()


# کدهای خطا در ERROR_MESSAGES نگهداری می‌شوند؛ _RAW فقط برای ترجمه‌ی متن‌های رابط کاربری است.
# آزمون دستی: T("json-import-failed") باید خود کلید را برگرداند.
_RAW = r"""
شارژ | Charge | رسوم | Aidat | Gebühr | Charge | 物业费 | 管理費 | 관리비
پرداختی | Contribution | مساهمة | Katkı | Beitrag | Contribution | 缴款 | 拠出金 | 분담금
فروردین | Farvardin | فروردين | Farvardin | Farvardin | Farvardin | Farvardin | Farvardin | Farvardin
اردیبهشت | Ordibehesht | أرديبهشت | Ordibehesht | Ordibehescht | Ordibehesht | Ordibehesht | Ordibehesht | Ordibehesht
خرداد | Khordad | خرداد | Khordad | Chordad | Khordad | Khordad | Khordad | Khordad
تیر | Tir | تير | Tir | Tir | Tir | Tir | Tir | Tir
مرداد | Mordad | مرداد | Mordad | Mordad | Mordad | Mordad | Mordad | Mordad
شهریور | Shahrivar | شهريور | Şehrivar | Schahriwar | Shahrivar | Shahrivar | Shahrivar | Shahrivar
مهر | Mehr | مهر | Mehr | Mehr | Mehr | Mehr | Mehr | Mehr
آبان | Aban | آبان | Aban | Aban | Aban | Aban | Aban | Aban
آذر | Azar | آذر | Azar | Azar | Azar | Azar | Azar | Azar
دی | Dey | دي | Dey | Dei | Dey | Dey | Dey | Dey
بهمن | Bahman | بهمن | Bahman | Bahman | Bahman | Bahman | Bahman | Bahman
اسفند | Esfand | إسفند | Esfand | Esfand | Esfand | Esfand | Esfand | Esfand
خالی | Vacant | شاغر | Boş | Leer | Libre | 空置 | 空室 | 공실
مالک | Owner | المالك | Malik | Eigentümer | Propriétaire | 业主 | 所有者 | 소유자
مستأجر | Tenant | المستأجر | Kiracı | Mieter | Locataire | 租户 | 賃借人 | 임차인
بهار | Spring | الربيع | İlkbahar | Frühling | Printemps | 春季 | 春 | 봄
تابستان | Summer | الصيف | Yaz | Sommer | Été | 夏季 | 夏 | 여름
پاییز | Autumn | الخريف | Sonbahar | Herbst | Automne | 秋季 | 秋 | 가을
زمستان | Winter | الشتاء | Kış | Winter | Hiver | 冬季 | 冬 | 겨울
ذخیره | Save | حفظ | Kaydet | Speichern | Enregistrer | 保存 | 保存 | 저장
گزارش ایجاد شد. | Report created. | تم إنشاء التقرير. | Rapor oluşturuldu. | Bericht erstellt. | Rapport créé. | 报告已生成。 | レポートを作成しました。 | 보고서가 생성되었습니다.
واحد | Unit | وحدة | Daire | Einheit | Logement | 单元 | 部屋 | 세대
نام | Name | الاسم | Ad | Name | Nom | 姓名 | 名前 | 이름
نوع | Type | النوع | Tür | Typ | Type | 类型 | 種類 | 유형
واریزی | Amount | المبلغ | Tutar | Betrag | Montant | 金额 | 金額 | 금액
حق‌السهم | Share | الحصة | Pay | Anteil | Quote-part | 应摊份额 | 分担額 | 분담액
بدهکاری ماه‌های قبل | Debt from Previous Months | دين الأشهر السابقة | Önceki Aylardan Borç | Schulden aus Vormonaten | Dette des mois précédents | 往月欠款 | 前月までの未払い | 이전 달 미납액
بستانکاری ماه‌های قبل | Credit from Previous Months | رصيد دائن من الأشهر السابقة | Önceki Aylardan Alacak | Guthaben aus Vormonaten | Crédit des mois précédents | 往月余额 | 前月までの過払い | 이전 달 선납액
قابل واریز | Amount Due | المبلغ المستحق | Ödenecek Tutar | Fälliger Betrag | Montant à payer | 应缴金额 | 支払うべき額 | 납부할 금액
مانده حساب | Balance | الرصيد | Bakiye | Saldo | Solde | 余额 | 残高 | 잔액
تاریخ | Date | التاريخ | Tarih | Datum | Date | 日期 | 日付 | 날짜
توضیحات | Notes | ملاحظات | Notlar | Notizen | Notes | 备注 | メモ | 메모
نوع هزینه | Expense Type | نوع المصروف | Gider Türü | Ausgabenart | Type de dépense | 费用类型 | 経費の種類 | 지출 유형
دسته‌بندی | Category | الفئة | Kategori | Kategorie | Catégorie | 类别 | カテゴリ | 분류
مبلغ | Amount | المبلغ | Tutar | Betrag | Montant | 金额 | 金額 | 금액
عنوان | Title | العنوان | Başlık | Titel | Titre | 标题 | タイトル | 제목
صفحه اصلی | Home | الرئيسية | Ana Sayfa | Startseite | Accueil | 主页 | ホーム | 홈
ثبت ماهانه | Monthly Entry | القيد الشهري | Aylık Kayıt | Monatserfassung | Saisie mensuelle | 月度登记 | 月次入力 | 월별 입력
مدیریت واحدها | Manage Units | إدارة الوحدات | Daireleri Yönet | Einheiten verwalten | Gérer les logements | 管理单元 | 部屋の管理 | 세대 관리
بدهکاران | Debtors | المدينون | Borçlular | Schuldner | Débiteurs | 欠款住户 | 未払い者 | 미납자
تنظیمات | Settings | الإعدادات | Ayarlar | Einstellungen | Paramètres | 设置 | 設定 | 설정
رسید پرداخت | Payment Receipt | إيصال الدفع | Ödeme Makbuzu | Zahlungsbeleg | Reçu de paiement | 付款收据 | 支払い領収書 | 납부 영수증
هزینه‌ها | Expenses | المصروفات | Giderler | Ausgaben | Dépenses | 费用 | 経費 | 지출
فایل Excel ایجاد شد. | The Excel file was created. | تم إنشاء ملف Excel. | Excel dosyası oluşturuldu. | Die Excel-Datei wurde erstellt. | Le fichier Excel a été créé. | Excel 文件已生成。 | Excelファイルを作成しました。 | Excel 파일이 생성되었습니다.
واحد {} | Unit {} | الوحدة {} | Daire {} | Einheit {} | Logement {} | {}号单元 | 部屋 {} | {}호
گزارش مالی سالانه PDF | Annual Financial Report (PDF) | التقرير المالي السنوي PDF | Yıllık Mali Rapor (PDF) | Jahresfinanzbericht (PDF) | Rapport financier annuel (PDF) | 年度财务报告（PDF） | 年次会計レポート（PDF） | 연간 재무 보고서(PDF)
خروجی Excel سالانه | Annual Excel Export | تصدير Excel السنوي | Yıllık Excel Çıktısı | Jahres-Excel-Export | Export Excel annuel | 导出年度Excel | 年次Excelエクスポート | 연간 Excel 내보내기
خروجی Excel ماهانه | Monthly Excel Export | تصدير Excel الشهري | Aylık Excel Çıktısı | Monatlicher Excel-Export | Export Excel mensuel | 导出月度Excel | 月次Excelエクスポート | 월간 Excel 내보내기
Excel ماهانه | Monthly Excel | Excel الشهري | Aylık Excel | Monats-Excel | Excel mensuel | 月度 Excel | 月次 Excel | 월간 Excel
Excel ماهانه — دریافتی‌ها | Monthly Excel — Receipts | Excel الشهري — المقبوضات | Aylık Excel — Tahsilatlar | Monats-Excel — Einnahmen | Excel mensuel — Encaissements | 月度 Excel — 收款 | 月次 Excel — 受取 | 월간 Excel — 수입액
Excel ماهانه — هزینه‌ها | Monthly Excel — Expenses | Excel الشهري — المصروفات | Aylık Excel — Giderler | Monats-Excel — Ausgaben | Excel mensuel — Dépenses | 月度 Excel — 费用 | 月次 Excel — 支出 | 월간 Excel — 지출
Excel ماهانه — درآمدهای متفرقه | Monthly Excel — Miscellaneous Income | Excel الشهري — الإيرادات المتنوعة | Aylık Excel — Diğer Gelirler | Monats-Excel — Sonstige Einnahmen | Excel mensuel — Revenus divers | 月度 Excel — 其他收入 | 月次 Excel — その他の収入 | 월간 Excel — 기타 수입
دسته‌بندی هزینه‌ها | Expense Categories | فئات المصروفات | Gider Kategorileri | Ausgabenkategorien | Catégories de dépenses | 费用类别 | 経費カテゴリ | 지출 분류
تومان | Toman | تومان | Toman | Toman | tomans | 土曼 | トマン | 토만
گزارش PDF | PDF Report | تقرير PDF | PDF Raporu | PDF-Bericht | Rapport PDF | PDF报告 | PDFレポート | PDF 보고서
ثبت پرداخت جدید | Add Payment | تسجيل دفعة جديدة | Yeni Ödeme Ekle | Neue Zahlung erfassen | Nouveau paiement | 新增付款 | 支払いを追加 | 새 납부 등록
ویرایش انتخاب | Edit Selected | تعديل المحدد | Seçileni Düzenle | Auswahl bearbeiten | Modifier la sélection | 编辑所选 | 選択を編集 | 선택 항목 수정
حذف انتخاب | Delete Selected | حذف المحدد | Seçileni Sil | Auswahl löschen | Supprimer la sélection | 删除所选 | 選択を削除 | 선택 항목 삭제
ثبت هزینه جدید | Add Expense | تسجيل مصروف جديد | Yeni Gider Ekle | Neue Ausgabe erfassen | Nouvelle dépense | 新增费用 | 経費を追加 | 새 지출 등록
دسته‌بندی‌ها | Categories | الفئات | Kategoriler | Kategorien | Catégories | 类别 | カテゴリ | 분류
افزودن واحد | Add Unit | إضافة وحدة | Daire Ekle | Einheit hinzufügen | Ajouter un logement | 添加单元 | 部屋を追加 | 세대 추가
ویرایش واحد | Edit Unit | تعديل الوحدة | Daireyi Düzenle | Einheit bearbeiten | Modifier le logement | 编辑单元 | 部屋を編集 | 세대 수정
حذف واحد | Delete Unit | حذف الوحدة | Daireyi Sil | Einheit löschen | Supprimer le logement | 删除单元 | 部屋を削除 | 세대 삭제
خروجی PDF | Export PDF | تصدير PDF | PDF Çıktısı | PDF exportieren | Exporter en PDF | 导出PDF | PDFを出力 | PDF 내보내기
تنظیمات منطقی (چندحسابی) | Account Settings (Multi-account) | إعدادات الحسابات (متعددة) | Hesap Ayarları (Çoklu hesap) | Kontoeinstellungen (Mehrere Konten) | Paramètres des comptes (multi-comptes) | 账户设置（多账户） | アカウント設定（複数口座） | 계정 설정(다중 계좌)
مشخصات کلی ساختمان | General Building Details | تفاصيل المبنى العامة | Genel Bina Bilgileri | Allgemeine Gebäudedaten | Détails généraux du bâtiment | 楼宇基本信息 | 建物の基本情報 | 건물 기본 정보
موجودی اولیه کارت اول | Initial Balance of First Account | الرصيد الابتدائي للحساب الأول | Birinci Hesabın Başlangıç Bakiyesi | Anfangssaldo des ersten Kontos | Solde initial du premier compte | 第一账户初始余额 | 1つ目の口座の初期残高 | 첫 번째 계좌 초기 잔액
موجودی اولیه کارت دوم | Initial Balance of Second Account | الرصيد الابتدائي للحساب الثاني | İkinci Hesabın Başlangıç Bakiyesi | Anfangssaldo des zweiten Kontos | Solde initial du second compte | 第二账户初始余额 | 2つ目の口座の初期残高 | 두 번째 계좌 초기 잔액
تنظیمات ظاهری نرم‌افزار | Software Appearance Settings | إعدادات مظهر البرنامج | Yazılım Görünüm Ayarları | Darstellungseinstellungen der Software | Paramètres d'apparence du logiciel | 软件外观设置 | ソフトウェアの外観設定 | 소프트웨어 화면 설정
مدیریت حساب‌ها و کارت‌های مالی | Manage Accounts & Cards | إدارة الحسابات والبطاقات المالية | Hesap ve Kartları Yönet | Konten und Karten verwalten | Gérer les comptes et cartes | 管理账户与银行卡 | 口座とカードの管理 | 계좌 및 카드 관리
وضعیت چندحسابی | Multi-account Status | حالة الحسابات المتعددة | Çoklu Hesap Durumu | Status Mehrfachkonten | État multi-comptes | 多账户状态 | 複数口座の状態 | 다중 계좌 상태
نسخه پشتیبان ایجاد شد. | Backup created. | تم إنشاء النسخة الاحتياطية. | Yedek oluşturuldu. | Sicherung erstellt. | Sauvegarde créée. | 备份已创建。 | バックアップを作成しました。 | 백업이 생성되었습니다.
پشتیبان با موفقیت بازیابی شد. | Backup restored successfully. | تمت استعادة النسخة الاحتياطية بنجاح. | Yedek başarıyla geri yüklendi. | Sicherung erfolgreich wiederhergestellt. | Sauvegarde restaurée avec succès. | 备份已成功恢复。 | バックアップを復元しました。 | 백업이 복원되었습니다.
خطا | Error | خطأ | Hata | Fehler | Erreur | 错误 | エラー | 오류
برای گزارش PDF نصب کنید:\npip install reportlab | To create PDF reports, install:\npip install reportlab | لإنشاء تقارير PDF ثبّت:\npip install reportlab | PDF raporu için şunu kurun:\npip install reportlab | Für PDF-Berichte installieren Sie:\npip install reportlab | Pour créer des rapports PDF, installez :\npip install reportlab | 生成PDF报告请安装：\npip install reportlab | PDFレポートには次をインストール：\npip install reportlab | PDF 보고서를 만들려면 설치하세요:\npip install reportlab
فونت فارسی برای PDF پیدا نشد. فایل Vazirmatn.ttf را در پوشه‌ی fonts کنار برنامه قرار دهید. | No Persian font was found for PDF. Put Vazirmatn.ttf in the "fonts" folder next to the program. | لم يتم العثور على خط فارسي لـ PDF. ضع ملف Vazirmatn.ttf في مجلد fonts بجانب البرنامج. | PDF için Farsça yazı tipi bulunamadı. Vazirmatn.ttf dosyasını programın yanındaki "fonts" klasörüne koyun. | Für das PDF wurde keine persische Schriftart gefunden. Legen Sie Vazirmatn.ttf in den Ordner „fonts“ neben dem Programm. | Aucune police persane trouvée pour le PDF. Placez Vazirmatn.ttf dans le dossier « fonts » à côté du programme. | 未找到可用于PDF的波斯语字体。请将 Vazirmatn.ttf 放在程序旁的 fonts 文件夹中。 | PDF用のペルシア語フォントが見つかりません。Vazirmatn.ttf をプログラムと同じ場所の fonts フォルダに置いてください。 | PDF용 페르시아어 글꼴을 찾을 수 없습니다. Vazirmatn.ttf를 프로그램 옆 fonts 폴더에 넣으세요.
خلاصه مالی | Financial Summary | الملخص المالي | Mali Özet | Finanzübersicht | Résumé financier | 财务摘要 | 会計サマリー | 재무 요약
گزارش مالی سال {} با موفقیت ایجاد شد. | The financial report for {} was created successfully. | تم إنشاء التقرير المالي لسنة {} بنجاح. | {} yılı mali raporu başarıyla oluşturuldu. | Der Finanzbericht für {} wurde erstellt. | Le rapport financier de {} a été créé avec succès. | {}年度财务报告已成功生成。 | {}年の会計レポートを作成しました。 | {}년 재무 보고서가 생성되었습니다.
پرداخت پیدا نشد. | Payment not found. | لم يتم العثور على الدفعة. | Ödeme bulunamadı. | Zahlung nicht gefunden. | Paiement introuvable. | 未找到该付款。 | 支払いが見つかりません。 | 납부 내역을 찾을 수 없습니다.
رسید ایجاد شد. | Receipt created. | تم إنشاء الإيصال. | Makbuz oluşturuldu. | Beleg erstellt. | Reçu créé. | 收据已生成。 | 領収書を作成しました。 | 영수증이 생성되었습니다.
برای خروجی Excel نصب کنید:\npip install openpyxl | To export Excel files, install:\npip install openpyxl | لتصدير ملفات Excel ثبّت:\npip install openpyxl | Excel çıktısı için şunu kurun:\npip install openpyxl | Für den Excel-Export installieren Sie:\npip install openpyxl | Pour exporter en Excel, installez :\npip install openpyxl | 导出Excel请安装：\npip install openpyxl | Excelに出力するには次をインストール：\npip install openpyxl | Excel로 내보내려면 설치하세요:\npip install openpyxl
مدیریت ساختمان | Building Manager | إدارة المبنى | Bina Yönetimi | Gebäudeverwaltung | Gestion de l'immeuble | 楼宇管理 | 建物管理 | 건물 관리
توجه | Notice | تنبيه | Bilgi | Hinweis | Information | 提示 | お知らせ | 알림
هشدار | Warning | تحذير | Uyarı | Warnung | Avertissement | 警告 | 警告 | 경고
تأیید | Confirm | تأكيد | Onayla | Bestätigen | Confirmer | 确认 | 確認 | 확인
شارژ و پرداختی‌ها | Charges & Contributions | الرسوم والمساهمات | Aidat ve Katkılar | Gebühren & Beiträge | Charges et contributions | 物业费与缴款 | 管理費と拠出金 | 관리비 및 분담금
مجموع واریزی‌ها: {} تومان | Total deposits: {} Toman | إجمالي الإيداعات: {} تومان | Toplam yatırım: {} Toman | Summe der Einzahlungen: {} Toman | Total des versements : {} tomans | 存款合计：{} 土曼 | 入金合計：{} トマン | 입금 합계: {} 토만
ابتدا حداقل یک واحد ثبت کنید. | Please add at least one unit first. | يرجى إضافة وحدة واحدة على الأقل أولاً. | Lütfen önce en az bir daire ekleyin. | Bitte legen Sie zuerst mindestens eine Einheit an. | Veuillez d'abord ajouter au moins un logement. | 请先至少添加一个单元。 | 先に部屋を1つ以上登録してください。 | 먼저 세대를 하나 이상 등록하세요.
ابتدا یک مورد را انتخاب کنید. | Please select an item first. | يرجى اختيار عنصر أولاً. | Lütfen önce bir öğe seçin. | Bitte wählen Sie zuerst einen Eintrag aus. | Veuillez d'abord sélectionner un élément. | 请先选择一项。 | 先に項目を選択してください。 | 먼저 항목을 선택하세요.
یک پرداخت را انتخاب کنید. | Please select a payment. | يرجى اختيار دفعة. | Lütfen bir ödeme seçin. | Bitte wählen Sie eine Zahlung aus. | Veuillez sélectionner un paiement. | 请选择一笔付款。 | 支払いを選択してください。 | 납부 내역을 선택하세요.
مجموع هزینه: {} تومان | Total expenses: {} Toman | إجمالي المصروفات: {} تومان | Toplam gider: {} Toman | Gesamtausgaben: {} Toman | Total des dépenses : {} tomans | 费用合计：{} 土曼 | 経費合計：{} トマン | 지출 합계: {} 토만
هزینه پیدا نشد. | Expense not found. | لم يتم العثور على المصروف. | Gider bulunamadı. | Ausgabe nicht gefunden. | Dépense introuvable. | 未找到该费用。 | 経費が見つかりません。 | 지출 내역을 찾을 수 없습니다.
واحد پیدا نشد. | Unit not found. | لم يتم العثور على الوحدة. | Daire bulunamadı. | Einheit nicht gefunden. | Logement introuvable. | 未找到该单元。 | 部屋が見つかりません。 | 세대를 찾을 수 없습니다.
شماره واحد | Unit Number | رقم الوحدة | Daire No | Einheitsnummer | Numéro du logement | 单元编号 | 部屋番号 | 세대 번호
طبقه | Floor | الطابق | Kat | Etage | Étage | 楼层 | 階 | 층
وضعیت | Status | الحالة | Durum | Status | Statut | 状态 | 状態 | 상태
نام مالک | Owner Name | اسم المالك | Malik Adı | Name des Eigentümers | Nom du propriétaire | 业主姓名 | 所有者名 | 소유자 이름
تلفن مالک | Owner Phone | هاتف المالك | Malik Telefonu | Telefon des Eigentümers | Téléphone du propriétaire | 业主电话 | 所有者の電話 | 소유자 전화
نام مستأجر | Tenant Name | اسم المستأجر | Kiracı Adı | Name des Mieters | Nom du locataire | 租户姓名 | 賃借人名 | 임차인 이름
تلفن مستأجر | Tenant Phone | هاتف المستأجر | Kiracı Telefonu | Telefon des Mieters | Téléphone du locataire | 租户电话 | 賃借人の電話 | 임차인 전화
ابتدا یک واحد را انتخاب کنید. | Please select a unit first. | يرجى اختيار وحدة أولاً. | Lütfen önce bir daire seçin. | Bitte wählen Sie zuerst eine Einheit aus. | Veuillez d'abord sélectionner un logement. | 请先选择一个单元。 | 先に部屋を選択してください。 | 먼저 세대를 선택하세요.
واحد غیرفعال شد. | The unit was deactivated. | تم تعطيل الوحدة. | Daire devre dışı bırakıldı. | Die Einheit wurde deaktiviert. | Le logement a été désactivé. | 单元已停用。 | 部屋を無効にしました。 | 세대가 비활성화되었습니다.
جمع مانده: {} تومان | Total outstanding: {} Toman | إجمالي المتبقي: {} تومان | Toplam kalan: {} Toman | Gesamtrest: {} Toman | Total restant : {} tomans | 余额合计：{} 土曼 | 残高合計：{} トマン | 잔액 합계: {} 토만
مدیریت دسته‌بندی هزینه‌ها | Manage Expense Categories | إدارة فئات المصروفات | Gider Kategorilerini Yönet | Ausgabenkategorien verwalten | Gérer les catégories de dépenses | 管理费用类别 | 経費カテゴリの管理 | 지출 분류 관리
افزودن دسته‌بندی | Add Category | إضافة فئة | Kategori Ekle | Kategorie hinzufügen | Ajouter une catégorie | 添加类别 | カテゴリを追加 | 분류 추가
ویرایش دسته‌بندی | Edit Category | تعديل الفئة | Kategoriyi Düzenle | Kategorie bearbeiten | Modifier la catégorie | 编辑类别 | カテゴリを編集 | 분류 수정
فایل انتخاب‌شده همین پایگاه داده فعلی است. | The selected file is the current database itself. | الملف المحدد هو قاعدة البيانات الحالية نفسها. | Seçilen dosya mevcut veritabanının kendisi. | Die gewählte Datei ist die aktuelle Datenbank. | Le fichier sélectionné est la base de données actuelle. | 所选文件就是当前数据库。 | 選択したファイルは現在のデータベースです。 | 선택한 파일은 현재 데이터베이스입니다.
تمام اطلاعات فعلی با پشتیبان جایگزین شود؟ | Replace all current data with the backup? | هل تريد استبدال جميع البيانات الحالية بالنسخة الاحتياطية؟ | Tüm mevcut veriler yedekle değiştirilsin mi? | Alle aktuellen Daten durch die Sicherung ersetzen? | Remplacer toutes les données actuelles par la sauvegarde ? | 要用备份替换当前所有数据吗？ | 現在のデータをすべてバックアップで置き換えますか？ | 현재 모든 데이터를 백업으로 교체할까요?
برای نمایش درست فارسی در PDF نصب کنید:\npip install arabic-reshaper python-bidi | To display Persian text correctly in PDFs, install:\npip install arabic-reshaper python-bidi | لعرض الفارسية بشكل صحيح في PDF ثبّت:\npip install arabic-reshaper python-bidi | PDF'te Farsçanın doğru görünmesi için kurun:\npip install arabic-reshaper python-bidi | Damit Persisch im PDF korrekt angezeigt wird, installieren Sie:\npip install arabic-reshaper python-bidi | Pour afficher correctement le persan dans les PDF, installez :\npip install arabic-reshaper python-bidi | 要在PDF中正确显示波斯语，请安装：\npip install arabic-reshaper python-bidi | PDFでペルシア語を正しく表示するには次をインストール：\npip install arabic-reshaper python-bidi | PDF에서 페르시아어를 올바르게 표시하려면 설치하세요:\npip install arabic-reshaper python-bidi
ساخت یا ذخیره PDF ناموفق بود:\n{} | Creating or saving the PDF failed:\n{} | فشل إنشاء أو حفظ ملف PDF:\n{} | PDF oluşturulamadı veya kaydedilemedi:\n{} | PDF konnte nicht erstellt oder gespeichert werden:\n{} | Échec de la création ou de l'enregistrement du PDF :\n{} | 生成或保存PDF失败：\n{} | PDFの作成または保存に失敗しました：\n{} | PDF를 만들거나 저장하지 못했습니다:\n{}
تلفن | Phone | الهاتف | Telefon | Telefon | Téléphone | 电话 | 電話 | 전화
بدهی ماه‌های قبل | Debt from Previous Months | دين الأشهر السابقة | Önceki Aylardan Borç | Schulden aus Vormonaten | Dette des mois précédents | 往月欠款 | 前月までの未払い | 이전 달 미납액
پرداخت‌شده | Paid | مدفوع | Ödenen | Bezahlt | Payé | 已付 | 支払済み | 납부액
مانده | Remaining | المتبقي | Kalan | Rest | Reste | 余额 | 残り | 잔액
ذخیره‌ی فایل انجام نشد:\n{} | Could not save the file:\n{} | تعذر حفظ الملف:\n{} | Dosya kaydedilemedi:\n{} | Die Datei konnte nicht gespeichert werden:\n{} | Impossible d'enregistrer le fichier :\n{} | 无法保存文件：\n{} | ファイルを保存できませんでした：\n{} | 파일을 저장하지 못했습니다:\n{}
پشتیبان‌گیری | Back up | نسخ احتياطي | Yedekle | Sichern | Sauvegarder | 备份 | バックアップ | 백업
بازیابی پشتیبان | Restore backup | استعادة النسخة الاحتياطية | Yedeği geri yükle | Sicherung wiederherstellen | Restaurer la sauvegarde | 恢复备份 | バックアップを復元 | 백업 복원
خروج | Exit | خروج | Çıkış | Beenden | Quitter | 退出 | 終了 | 종료
پرونده | File | ملف | Dosya | Datei | Fichier | 文件 | ファイル | 파일
واحدها | Units | الوحدات | Daireler | Einheiten | Logements | 单元 | 部屋 | 세대
مالکان | Owners | المالكون | Malikler | Eigentümer | Propriétaires | 业主 | 所有者 | 소유자
مستأجران | Tenants | المستأجرون | Kiracılar | Mieter | Locataires | 租户 | 賃借人 | 임차인
موجودی فعلی {} | Current balance: {} | الرصيد الحالي: {} | Güncel bakiye: {} | Aktueller Kontostand: {} | Solde actuel : {} | 当前余额：{} | 現在の残高：{} | 현재 잔액: {}
شروع ماه {} | Start of month: {} | بداية الشهر: {} | Ay başı: {} | Monatsanfang: {} | Début du mois : {} | 月初：{} | 月初：{} | 월초: {}
پایان ماه {} | End of month: {} | نهاية الشهر: {} | Ay sonu: {} | Monatsende: {} | Fin du mois : {} | 月末：{} | 月末：{} | 월말: {}
کل شارژ تعیین‌شده | Total assessed charge | إجمالي الرسوم المحددة | Belirlenen toplam aidat | Festgelegte Gesamtgebühr | Total des charges fixées | 已设定物业费合计 | 設定済み管理費合計 | 책정된 관리비 합계
واریزی شارژ به {} | Charge deposits to {} | إيداعات الرسوم إلى {} | {} hesabına aidat yatırımı | Gebühreneingänge auf {} | Versements de charges vers {} | 物业费存入 {} | 管理費の入金先 {} | 관리비 입금: {}
بدهی شارژ واحدها | Units' charge debt | ديون رسوم الوحدات | Dairelerin aidat borcu | Gebührenschulden der Einheiten | Dettes de charges des logements | 各单元物业费欠款 | 部屋の管理費未払い | 세대 관리비 미납액
هزینه از {} | Expenses from {} | المصروفات من {} | {} kaynaklı gider | Ausgaben von {} | Dépenses depuis {} | 来自 {} 的支出 | {} からの経費 | {} 지출
پرداخت انتخاب‌شده حذف شود؟ | Delete the selected payment? | هل تريد حذف الدفعة المحددة؟ | Seçilen ödeme silinsin mi? | Die gewählte Zahlung löschen? | Supprimer le paiement sélectionné ? | 要删除所选付款吗？ | 選択した支払いを削除しますか？ | 선택한 납부를 삭제할까요?
مبلغ باید عددی باشد. | The amount must be a number. | يجب أن يكون المبلغ رقماً. | Tutar sayı olmalıdır. | Der Betrag muss eine Zahl sein. | Le montant doit être un nombre. | 金额必须是数字。 | 金額は数値で入力してください。 | 금액은 숫자여야 합니다.
این مبلغ برای {} تا پایان سال {} اعمال شود؟ | Apply this amount from {} to the end of year {}? | هل تريد تطبيق هذا المبلغ من {} حتى نهاية السنة {}؟ | Bu tutar {} ayından {} yılı sonuna kadar uygulansın mı? | Diesen Betrag ab {} bis zum Ende des Jahres {} anwenden? | Appliquer ce montant de {} jusqu'à la fin de l'année {} ? | 是否将此金额从 {} 应用到 {} 年底？ | この金額を {} から {} 年末まで適用しますか？ | 이 금액을 {}부터 {}년 말까지 적용할까요?
حذف انجام نشد:\n{} | Deletion failed:\n{} | فشل الحذف:\n{} | Silme başarısız:\n{} | Löschen fehlgeschlagen:\n{} | Échec de la suppression :\n{} | 删除失败：\n{} | 削除に失敗しました：\n{} | 삭제에 실패했습니다:\n{}
ویرایش پرداخت | Edit Payment | تعديل الدفعة | Ödemeyi Düzenle | Zahlung bearbeiten | Modifier le paiement | 编辑付款 | 支払いを編集 | 납부 수정
ثبت پرداخت | Record Payment | تسجيل دفعة | Ödeme Kaydet | Zahlung erfassen | Enregistrer un paiement | 登记付款 | 支払いを記録 | 납부 기록
هزینه انتخاب‌شده حذف شود؟ | Delete the selected expense? | هل تريد حذف المصروف المحدد؟ | Seçilen gider silinsin mi? | Die gewählte Ausgabe löschen? | Supprimer la dépense sélectionnée ? | 要删除所选费用吗？ | 選択した経費を削除しますか？ | 선택한 지출을 삭제할까요?
ویرایش هزینه | Edit Expense | تعديل المصروف | Gideri Düzenle | Ausgabe bearbeiten | Modifier la dépense | 编辑费用 | 経費を編集 | 지출 수정
ثبت هزینه | Record Expense | تسجيل مصروف | Gider Kaydet | Ausgabe erfassen | Enregistrer une dépense | 登记费用 | 経費を記録 | 지출 기록
فعال | Enabled | مفعّل | Etkin | Aktiv | Activé | 启用 | 有効 | 활성
وضعیت واحد | Unit Status | حالة الوحدة | Daire Durumu | Einheitenstatus | Statut du logement | 单元状态 | 部屋の状態 | 세대 상태
واحد فعال است | Unit is active | الوحدة نشطة | Daire aktif | Einheit ist aktiv | Logement actif | 单元启用中 | 有効な部屋 | 활성 세대
این شماره‌ی واحد قبلاً ثبت شده است. | This unit number already exists. | رقم الوحدة هذا مسجل مسبقاً. | Bu daire numarası zaten kayıtlı. | Diese Einheitennummer existiert bereits. | Ce numéro de logement existe déjà. | 该单元编号已存在。 | この部屋番号は既に登録されています。 | 이미 등록된 세대 번호입니다.
این واحد سابقه‌ی مالی دارد؛ برای حفظ تاریخچه‌ی پرداخت‌ها حذف نمی‌شود و غیرفعال می‌شود. ادامه می‌دهید؟ | This unit has financial history. To keep the payment history it will be deactivated instead of deleted. Continue? | لهذه الوحدة سجل مالي. للحفاظ على تاريخ المدفوعات سيتم تعطيلها بدلاً من حذفها. هل تريد المتابعة؟ | Bu dairenin mali geçmişi var. Ödeme geçmişini korumak için silinmek yerine devre dışı bırakılacak. Devam edilsin mi? | Diese Einheit hat Buchungen. Um die Zahlungshistorie zu erhalten, wird sie deaktiviert statt gelöscht. Fortfahren? | Ce logement a un historique financier. Pour le conserver, il sera désactivé au lieu d'être supprimé. Continuer ? | 该单元有财务记录。为保留付款历史，将停用而不是删除。是否继续？ | この部屋には会計履歴があります。履歴を残すため、削除ではなく無効にします。続行しますか？ | 이 세대에는 재무 기록이 있습니다. 납부 기록을 보존하기 위해 삭제하지 않고 비활성화합니다. 계속할까요?
واحد حذف شود؟ | Delete this unit? | هل تريد حذف هذه الوحدة؟ | Bu daire silinsin mi? | Diese Einheit löschen? | Supprimer ce logement ? | 要删除此单元吗？ | この部屋を削除しますか？ | 이 세대를 삭제할까요?
غیرفعال | Disabled | معطّل | Devre Dışı | Inaktiv | Désactivé | 停用 | 無効 | 비활성
پشتیبان‌گیری انجام نشد:\n{} | Backup failed:\n{} | فشل النسخ الاحتياطي:\n{} | Yedekleme başarısız:\n{} | Sicherung fehlgeschlagen:\n{} | Échec de la sauvegarde :\n{} | 备份失败：\n{} | バックアップに失敗しました：\n{} | 백업에 실패했습니다:\n{}
فایل پشتیبان سالم نیست. | The backup file is corrupted. | ملف النسخة الاحتياطية تالف. | Yedek dosyası bozuk. | Die Sicherungsdatei ist beschädigt. | Le fichier de sauvegarde est corrompu. | 备份文件已损坏。 | バックアップファイルが破損しています。 | 백업 파일이 손상되었습니다.
بازیابی انجام نشد:\n{} | Restore failed:\n{} | فشلت الاستعادة:\n{} | Geri yükleme başarısız:\n{} | Wiederherstellung fehlgeschlagen:\n{} | Échec de la restauration :\n{} | 恢复失败：\n{} | 復元に失敗しました：\n{} | 복원에 실패했습니다:\n{}
کل پرداختی تعیین‌شده | Total assessed contributions | إجمالي المساهمات المحددة | Belirlenen toplam katkı | Festgelegte Gesamtbeiträge | Total des contributions fixées | 已设定缴款额合计 | 設定済み拠出額合計 | 책정된 분담금 합계
واریزی به {} | Deposits to {} | إيداعات إلى {} | {} hesabına yatırılan | Einzahlungen auf {} | Versements vers {} | 存入 {} | 入金先 {} | 입금: {}
بدهی پرداختی واحدها | Units' contribution debt | ديون مساهمات الوحدات | Dairelerin katkı borcu | Beitragsschulden der Einheiten | Dettes de contributions des logements | 各单元缴款欠款 | 部屋の拠出金未払い | 세대 분담금 미납액
شارژ هر واحد ({}) | Charge per Unit ({}) | الرسوم لكل وحدة ({}) | Daire Başına Aidat ({}) | Gebühr pro Einheit ({}) | Charge par logement ({}) | 每单元物业费（{}） | 部屋ごとの管理費（{}） | 세대당 관리비({})
پرداختی هر واحد ({}) | Contribution per Unit ({}) | المساهمة لكل وحدة ({}) | Daire Başına Katkı ({}) | Beitrag pro Einheit ({}) | Contribution par logement ({}) | 每单元缴款额（{}） | 部屋ごとの拠出額（{}） | 세대당 분담금({})
تعیین مبلغ جداگانه برای واحدها | Set Individual Amounts for Units | تحديد مبالغ منفصلة للوحدات | Daireler İçin Ayrı Tutar Belirle | Einzelbeträge je Einheit festlegen | Définir des montants par logement | 为各单元单独设置金额 | 部屋ごとの金額を設定 | 세대별 금액 개별 설정
{} واحد فعال | {} active units | {} وحدة نشطة | {} aktif daire | {} aktive Einheiten | {} logements actifs | {} 个启用单元 | 有効な部屋 {} 件 | 활성 세대 {}개
یک دسته‌بندی را انتخاب کنید. | Please select a category. | يرجى اختيار فئة. | Lütfen bir kategori seçin. | Bitte wählen Sie eine Kategorie aus. | Veuillez sélectionner une catégorie. | 请选择一个类别。 | カテゴリを選択してください。 | 분류를 선택하세요.
دسته‌بندی «سایر» قابل حذف نیست. | The "Other" category cannot be deleted. | لا يمكن حذف فئة «أخرى». | "Diğer" kategorisi silinemez. | Die Kategorie „Sonstiges“ kann nicht gelöscht werden. | La catégorie « Autres » ne peut pas être supprimée. | “其他”类别不能删除。 | 「その他」カテゴリは削除できません。 | '기타' 분류는 삭제할 수 없습니다.
انصراف | Cancel | إلغاء | İptal | Abbrechen | Annuler | 取消 | キャンセル | 취소
فیلدهای الزامی را کامل کنید. | Please fill in the required fields. | يرجى ملء الحقول المطلوبة. | Lütfen zorunlu alanları doldurun. | Bitte füllen Sie die Pflichtfelder aus. | Veuillez remplir les champs obligatoires. | 请填写必填项。 | 必須項目を入力してください。 | 필수 항목을 입력하세요.
ماه قبل | Previous Month | الشهر السابق | Önceki Ay | Vorheriger Monat | Mois précédent | 上个月 | 前の月 | 이전 달
ماه بعد | Next Month | الشهر التالي | Sonraki Ay | Nächster Monat | Mois suivant | 下个月 | 次の月 | 다음 달
ماه‌های سال | Months of the Year | أشهر السنة | Yılın Ayları | Monate des Jahres | Mois de l'année | 全年月份 | 年間の月 | 연간 월별
کل شارژ | Total charge | إجمالي الرسوم | Toplam aidat | Gesamtgebühr | Total des charges | 物业费合计 | 管理費合計 | 관리비 합계
دریافتی | Received | المقبوض | Alınan | Eingenommen | Encaissé | 已收 | 受取額 | 수납액
هزینه | Expense | المصروف | Gider | Ausgabe | Dépense | 费用 | 経費 | 지출
پرداخت کامل: {0} — ناقص: {1} — پرداخت‌نشده: {2} | Fully paid: {0} — Partial: {1} — Unpaid: {2} | مدفوع بالكامل: {0} — جزئي: {1} — غير مدفوع: {2} | Tamamen ödenen: {0} — Kısmi: {1} — Ödenmemiş: {2} | Vollständig bezahlt: {0} — Teilweise: {1} — Unbezahlt: {2} | Payé intégralement : {0} — Partiel : {1} — Impayé : {2} | 全额付款：{0} — 部分付款：{1} — 未付款：{2} | 全額支払い：{0} — 一部支払い：{1} — 未払い：{2} | 완납: {0} — 부분 납부: {1} — 미납: {2}
اعمال تا پایان سال | Apply to Year End | تطبيق حتى نهاية السنة | Yıl Sonuna Kadar Uygula | Bis Jahresende anwenden | Appliquer jusqu'à fin d'année | 应用到年底 | 年末まで適用 | 연말까지 적용
کل: {0} — دریافتی: {1} — مانده وصول: {2} تومان | Total: {0} — Received: {1} — Outstanding: {2} Toman | الإجمالي: {0} — المقبوض: {1} — المتبقي للتحصيل: {2} تومان | Toplam: {0} — Alınan: {1} — Tahsil edilecek: {2} Toman | Gesamt: {0} — Eingenommen: {1} — Offen: {2} Toman | Total : {0} — Encaissé : {1} — Reste à encaisser : {2} tomans | 合计：{0} — 已收：{1} — 待收：{2} 土曼 | 合計：{0} — 受取：{1} — 未回収：{2} トマン | 합계: {0} — 수납: {1} — 미수: {2} 토만
برای هر واحد مبلغ دلخواه را وارد کنید. اگر خالی بماند، مبلغ پیش‌فرض ({}) اعمال می‌شود. | Enter a custom amount for each unit. If left empty, the default amount ({}) is applied. | أدخل مبلغاً مخصصاً لكل وحدة. إذا ترك فارغاً يُطبَّق المبلغ الافتراضي ({}). | Her daire için özel bir tutar girin. Boş bırakılırsa varsayılan tutar ({}) uygulanır. | Geben Sie für jede Einheit einen eigenen Betrag ein. Bleibt das Feld leer, gilt der Standardbetrag ({}). | Saisissez un montant personnalisé pour chaque logement. Si le champ est vide, le montant par défaut ({}) s'applique. | 请为每个单元输入自定义金额。留空则使用默认金额（{}）。 | 各部屋の金額を入力してください。空欄の場合は標準の金額（{}）が適用されます。 | 세대별 금액을 입력하세요. 비워 두면 기본 금액({})이 적용됩니다.
نمایش واحدهای غیرفعال | Show inactive units | إظهار الوحدات المعطلة | Devre dışı daireleri göster | Inaktive Einheiten anzeigen | Afficher les logements désactivés | 显示已停用单元 | 無効な部屋を表示 | 비활성 세대 표시
دسته‌بندی‌های هزینه‌ها | Expense Categories | فئات المصروفات | Gider Kategorileri | Ausgabenkategorien | Catégories de dépenses | 费用类别 | 経費カテゴリ | 지출 분류
نام دسته‌بندی | Category name | اسم الفئة | Kategori adı | Name der Kategorie | Nom de la catégorie | 类别名称 | カテゴリ名 | 분류 이름
این دسته‌بندی در {} هزینه استفاده شده است.\nابتدا این هزینه‌ها به «سایر» منتقل می‌شوند.\nادامه می‌دهید؟ | This category is used in {} expenses.\nThese expenses will first be moved to “Other”.\nContinue? | تُستخدم هذه الفئة في {} من المصروفات.\nسيتم نقل هذه المصروفات أولاً إلى «أخرى».\nهل تريد المتابعة؟ | Bu kategori {} giderde kullanılıyor.\nBu giderler önce “Diğer” kategorisine taşınacak.\nDevam edilsin mi? | Diese Kategorie wird in {} Ausgaben verwendet.\nDiese Ausgaben werden zuerst zu „Sonstige“ verschoben.\nFortfahren? | Cette catégorie est utilisée dans {} dépenses.\nCes dépenses seront d’abord transférées vers « Autre ».\nContinuer ? | 此类别用于 {} 条费用记录。\n这些费用将先转移到“其他”。\n是否继续？ | このカテゴリは {} 件の経費で使用されています。\nこれらの経費は先に「その他」へ移動されます。\n続行しますか？ | 이 분류는 {}개의 지출 항목에서 사용 중입니다.\n해당 지출은 먼저 “기타”로 이동됩니다.\n계속하시겠습니까?
افزودن | Add | إضافة | Ekle | Hinzufügen | Ajouter | 添加 | 追加 | 추가
ویرایش | Edit | تعديل | Düzenle | Bearbeiten | Modifier | 编辑 | 編集 | 수정
حذف | Delete | حذف | Sil | Löschen | Supprimer | 删除 | 削除 | 삭제
بستن | Close | إغلاق | Kapat | Schließen | Fermer | 关闭 | 閉じる | 닫기
پایگاه داده SQLite | SQLite database | قاعدة بيانات SQLite | SQLite veritabanı | SQLite-Datenbank | Base de données SQLite | SQLite 数据库 | SQLiteデータベース | SQLite 데이터베이스
همه فایل‌ها | All files | كل الملفات | Tüm dosyalar | Alle Dateien | Tous les fichiers | 所有文件 | すべてのファイル | 모든 파일
پاکسازی | Clear | مسح | Temizle | Leeren | Effacer | 清除 | クリア | 지우기
سال مالی | Financial Year | السنة المالية | Mali Yıl | Geschäftsjahr | Exercice | 财务年度 | 会計年度 | 회계 연도
مبلغ هر واحد | Amount per Unit | المبلغ لكل وحدة | Daire Başına Tutar | Betrag pro Einheit | Montant par logement | 每单元金额 | 部屋ごとの金額 | 세대당 금액
این دسته‌بندی قبلاً وجود دارد. | This category already exists. | هذه الفئة موجودة مسبقاً. | Bu kategori zaten var. | Diese Kategorie existiert bereits. | Cette catégorie existe déjà. | 该类别已存在。 | このカテゴリは既に存在します。 | 이미 있는 분류입니다.
این نام قبلاً وجود دارد. | This name already exists. | هذا الاسم موجود مسبقاً. | Bu ad zaten var. | Dieser Name existiert bereits. | Ce nom existe déjà. | 该名称已存在。 | この名前は既に存在します。 | 이미 있는 이름입니다.
جستجو و فیلتر | Search & Filter | بحث وتصفية | Ara ve Filtrele | Suchen & Filtern | Rechercher et filtrer | 搜索与筛选 | 検索とフィルター | 검색 및 필터
مبلغ باید بیشتر از صفر باشد. | The amount must be greater than zero. | يجب أن يكون المبلغ أكبر من صفر. | Tutar sıfırdan büyük olmalıdır. | Der Betrag muss größer als null sein. | Le montant doit être supérieur à zéro. | 金额必须大于零。 | 金額は0より大きくしてください。 | 금액은 0보다 커야 합니다.
تاریخ نامعتبر است. نمونه: {} | Invalid date. Example: {} | تاريخ غير صالح. مثال: {} | Geçersiz tarih. Örnek: {} | Ungültiges Datum. Beispiel: {} | Date invalide. Exemple : {} | 日期无效。示例：{} | 無効な日付です。例：{} | 날짜가 올바르지 않습니다. 예: {}
مرتب‌سازی: | Sort: | الترتيب: | Sıralama: | Sortierung: | Trier : | 排序： | 並べ替え： | 정렬:
ترتیب دستی | Manual order | ترتيب يدوي | Manuel sıralama | Manuelle Reihenfolge | Ordre manuel | 手动排序 | 手動順序 | 수동 정렬
اعمال | Apply | تطبيق | Uygula | Anwenden | Appliquer | 应用 | 適用 | 적용
گزارش ماهانه — خلاصه مالی | Monthly report — Financial summary | التقرير الشهري — الملخص المالي | Aylık rapor — Mali özet | Monatsbericht — Finanzübersicht | Rapport mensuel — Résumé financier | 月度报告 — 财务摘要 | 月次レポート — 財務概要 | 월간 보고서 — 재무 요약
گزارش ماهانه — هزینه‌ها | Monthly report — Expenses | التقرير الشهري — المصروفات | Aylık rapor — Giderler | Monatsbericht — Ausgaben | Rapport mensuel — Dépenses | 月度报告 — 费用 | 月次レポート — 支出 | 월간 보고서 — 지출
گزارش ماهانه — درآمدهای متفرقه | Monthly report — Miscellaneous income | التقرير الشهري — الإيرادات المتنوعة | Aylık rapor — Diğer gelirler | Monatsbericht — Sonstige Einnahmen | Rapport mensuel — Revenus divers | 月度报告 — 其他收入 | 月次レポート — その他の収入 | 월간 보고서 — 기타 수입
گزارش سالانه — درآمدهای متفرقه | Annual report — Miscellaneous income | التقرير السنوي — الإيرادات المتنوعة | Yıllık rapor — Diğer gelirler | Jahresbericht — Sonstige Einnahmen | Rapport annuel — Revenus divers | 年度报告 — 其他收入 | 年次レポート — その他の収入 | 연간 보고서 — 기타 수입
Excel سالانه — درآمدهای متفرقه | Annual Excel — Miscellaneous income | Excel السنوي — الإيرادات المتنوعة | Yıllık Excel — Diğer gelirler | Jahres-Excel — Sonstige Einnahmen | Excel annuel — Revenus divers | 年度 Excel — 其他收入 | 年次 Excel — その他の収入 | 연간 Excel — 기타 수입
گزارش ماهانه — دریافتی‌ها | Monthly report — Receipts | التقرير الشهري — المقبوضات | Aylık rapor — Tahsilatlar | Monatsbericht — Einnahmen | Rapport mensuel — Encaissements | 月度报告 — 收款 | 月次レポート — 受取 | 월간 보고서 — 수입액
گزارش سالانه — خلاصه مالی | Annual report — Financial summary | التقرير السنوي — الملخص المالي | Yıllık rapor — Mali özet | Jahresbericht — Finanzübersicht | Rapport annuel — Résumé financier | 年度报告 — 财务摘要 | 年次レポート — 財務概要 | 연간 보고서 — 재무 요약
گزارش سالانه — روند ماهانه | Annual report — Monthly trend | التقرير السنوي — الاتجاه الشهري | Yıllık rapor — Aylık eğilim | Jahresbericht — Monatsverlauf | Rapport annuel — Tendance mensuelle | 年度报告 — 月度趋势 | 年次レポート — 月別推移 | 연간 보고서 — 월별 추이
گزارش سالانه — هزینه‌ها بر اساس دسته‌بندی | Annual report — Expenses by category | التقرير السنوي — المصروفات حسب الفئة | Yıllık rapor — Kategoriye göre giderler | Jahresbericht — Ausgaben nach Kategorie | Rapport annuel — Dépenses par catégorie | 年度报告 — 按类别统计费用 | 年次レポート — カテゴリ別支出 | 연간 보고서 — 분류별 지출
گزارش سالانه — دریافتی‌ها | Annual report — Receipts | التقرير السنوي — المقبوضات | Yıllık rapor — Tahsilatlar | Jahresbericht — Einnahmen | Rapport annuel — Encaissements | 年度报告 — 收款 | 年次レポート — 受取 | 연간 보고서 — 수입액
گزارش سالانه — هزینه‌ها | Annual report — Expenses | التقرير السنوي — المصروفات | Yıllık rapor — Giderler | Jahresbericht — Ausgaben | Rapport annuel — Dépenses | 年度报告 — 费用 | 年次レポート — 支出 | 연간 보고서 — 지출
گزارش بدهکاران — جدول بدهکاران | Debtors report — Debtors table | تقرير المدينين — جدول المدينين | Borçlular raporu — Borçlular tablosu | Schuldnerbericht — Schuldnertabelle | Rapport des débiteurs — Tableau des débiteurs | 欠款人报告 — 欠款人表格 | 未払い者レポート — 未払い者一覧 | 미납자 보고서 — 미납자 표
Excel سالانه — خلاصه ماهانه | Annual Excel — Monthly summary | Excel السنوي — الملخص الشهري | Yıllık Excel — Aylık özet | Jahres-Excel — Monatsübersicht | Excel annuel — Résumé mensuel | 年度 Excel — 月度摘要 | 年次 Excel — 月次概要 | 연간 Excel — 월별 요약
Excel سالانه — دریافتی‌ها | Annual Excel — Receipts | Excel السنوي — المقبوضات | Yıllık Excel — Tahsilatlar | Jahres-Excel — Einnahmen | Excel annuel — Encaissements | 年度 Excel — 收款 | 年次 Excel — 受取 | 연간 Excel — 수입액
Excel سالانه — هزینه‌ها | Annual Excel — Expenses | Excel السنوي — المصروفات | Yıllık Excel — Giderler | Jahres-Excel — Ausgaben | Excel annuel — Dépenses | 年度 Excel — 费用 | 年次 Excel — 支出 | 연간 Excel — 지출
مبلغ از کم به زیاد | Amount: Low to High | المبلغ: من الأقل إلى الأعلى | Tutar: Artan | Betrag: Aufsteigend | Montant : croissant | 金额：从低到高 | 金額：昇順 | 금액: 낮은순
مبلغ از زیاد به کم | Amount: High to Low | المبلغ: من الأعلى إلى الأقل | Tutar: Azalan | Betrag: Absteigend | Montant : décroissant | 金额：从高到低 | 金額：降順 | 금액: 높은순
تاریخ از قدیم به جدید | Date: Oldest to Newest | التاريخ: من الأقدم إلى الأحدث | Tarih: Eskiden yeniye | Datum: Älteste zuerst | Date : du plus ancien au plus récent | 日期：从早到晚 | 日付：古い順 | 날짜: 오래된순
تاریخ از جدید به قدیم | Date: Newest to Oldest | التاريخ: من الأحدث إلى الأقدم | Tarih: Yeniden eskiye | Datum: Neueste zuerst | Date : du plus récent au plus ancien | 日期：从晚到早 | 日付：新しい順 | 날짜: 최신순
بر اساس واحدها | By unit | حسب الوحدة | Daireye göre | Nach Einheit | Par logement | 按单元 | 部屋別 | 세대별
مانده از کم به زیاد | Remaining: Low to High | المتبقي: من الأقل إلى الأعلى | Kalan: Artan | Restbetrag: Aufsteigend | Solde : croissant | 余额：从低到高 | 残額：昇順 | 잔액: 낮은순
مانده از زیاد به کم | Remaining: High to Low | المتبقي: من الأعلى إلى الأقل | Kalan: Azalan | Restbetrag: Absteigend | Solde : décroissant | 余额：从高到低 | 残額：降順 | 잔액: 높은순
بر اساس دسته‌بندی | By category | حسب الفئة | Kategoriye göre | Nach Kategorie | Par catégorie | 按类别 | カテゴリ別 | 분류별
بر اساس عنوان | By title | حسب العنوان | Başlığa göre | Nach Titel | Par Titel | 按标题 | タイトル別 | 제목별
بر اساس نوع هزینه | By expense type | حسب نوع المصروف | Gider türüne göre | Nach Ausgabenart | Par type de dépense | 按费用类型 | 費用種別 | 지출 유형별
بر اساس نوع پرداخت | By payment type | حسب نوع الدفع | Ödeme türüne göre | Nach Zahlungsart | Par type de paiement | 按付款类型 | 支払種別 | 납부 유형별
موجودی از کم به زیاد | Balance: Low to High | الرصيد: من الأقل إلى الأعلى | Bakiye: Artan | Kontostand: Aufsteigend | Solde : croissant | 余额：从低到高 | 残高：昇順 | 잔액: 낮은순
موجودی از زیاد به کم | Balance: High to Low | الرصيد: من الأعلى إلى الأقل | Bakiye: Azalan | Kontostand: Absteigend | Solde : décroissant | 余额：从高到低 | 残高：降順 | 잔액: 높은순
مجموع از کم به زیاد | Total: Low to High | الإجمالي: من الأقل إلى الأعلى | Toplam: Artan | Summe: Aufsteigend | Total : croissant | 总计：从低到高 | 合計：昇順 | 합계: 낮은순
مجموع از زیاد به کم | Total: High to Low | الإجمالي: من الأعلى إلى الأقل | Toplam: Azalan | Summe: Absteigend | Total : décroissant | 总计：从高到低 | 合計：降順 | 합계: 높은순
بر اساس نام | By name | حسب الاسم | Ada göre | Nach Name | Par nom | 按名称 | 名前順 | 이름순
بر اساس حساب | By account | حسب الحساب | Hesaba göre | Nach Konto | Par compte | 按账户 | 口座別 | 계좌별
درآمدهای متفرقه | Miscellaneous Income | الإيرادات المتنوعة | Diğer Gelirler | Sonstige Einnahmen | Revenus divers | 其他收入 | その他の収入 | 기타 수입
درآمد متفرقه | Miscellaneous income | دخل متنوع | Diğer gelir | Sonstige Einnahme | Revenu divers | 其他收入 | その他の収入 | 기타 수입
ثبت درآمد جدید | Add Income | إضافة دخل جديد | Yeni Gelir Ekle | Neue Einnahme erfassen | Ajouter un revenu | 添加收入 | 収入を追加 | 수입 추가
ویرایش درآمد متفرقه | Edit Miscellaneous Income | تعديل الإيرادات المتنوعة | Diğer Geliri Düzenle | Sonstige Einnahme bearbeiten | Modifier le revenu divers | 编辑其他收入 | その他の収入を編集 | 기타 수입 수정
ثبت درآمد متفرقه | Record Miscellaneous Income | تسجيل دخل متنوع | Diğer Gelir Kaydet | Sonstige Einnahme erfassen | Enregistrer un revenu divers | 记录其他收入 | その他の収入を記録 | 기타 수입 기록
مجموع درآمد متفرقه: {} تومان | Total miscellaneous income: {} Toman | إجمالي الإيرادات المتنوعة: {} تومان | Toplam diğer gelir: {} Toman | Sonstige Einnahmen gesamt: {} Toman | Total des revenus divers : {} tomans | 其他收入总额：{} 土曼 | その他の収入合計：{} トマン | 기타 수입 합계: {} 토만
درآمد انتخاب‌شده حذف شود؟ | Delete the selected income? | هل تريد حذف الدخل المحدد؟ | Seçilen gelir silinsin mi? | Ausgewählte Einnahme löschen? | Supprimer le revenu sélectionné ? | 删除所选收入？ | 選択した収入を削除しますか？ | 선택한 수입을 삭제할까요?
منبع درآمد | Income Source | مصدر الدخل | Gelir Kaynağı | Einnahmequelle | Source du revenu | 收入来源 | 収入源 | 수입 출처
تاریخ دریافت | Date Received | تاريخ الاستلام | Alınma Tarihi | Eingangsdatum | Date de réception | 收款日期 | 受取日 | 수령일
حساب مقصد | Destination Account | الحساب المستلم | Hedef Hesap | Zielkonto | Compte destinataire | 收款账户 | 入金先口座 | 입금 계좌
واریز به حساب | Deposit to Account | إيداع في الحساب | Hesaba Yatır | Auf Konto einzahlen | Verser sur le compte | 存入账户 | 口座に入金 | 계좌에 입금

مدیریت دسته‌بندی‌ها | Manage Categories | إدارة الفئات | Kategorileri Yönet | Kategorien verwalten | Gérer les catégories | 管理类别 | カテゴリを管理 | 분류 관리
دسته‌بندی منبع درآمد | Income Source Categories | فئات مصادر الدخل | Gelir Kaynağı Kategorileri | Einnahmequellen-Kategorien | Catégories de sources de revenus | 收入来源类别 | 収入源カテゴリ | 수입원 분류
منابع درآمد | Income Sources | مصادر الدخل | Gelir Kaynakları | Einnahmequellen | Sources de revenus | 收入来源 | 収入源 | 수입원
افزودن منبع درآمد | Add Income Source | إضافة مصدر دخل | Gelir Kaynağı Ekle | Einnahmequelle hinzufügen | Ajouter une source de revenu | 添加收入来源 | 収入源を追加 | 수입원 추가
ویرایش منبع درآمد | Edit Income Source | تعديل مصدر الدخل | Gelir Kaynağını Düzenle | Einnahmequelle bearbeiten | Modifier la source de revenu | 编辑收入来源 | 収入源を編集 | 수입원 수정
نام منبع درآمد | Income Source Name | اسم مصدر الدخل | Gelir Kaynağı Adı | Name der Einnahmequelle | Nom de la source de revenu | 收入来源名称 | 収入源名 | 수입원 이름
درآمد پیدا نشد. | Income not found. | لم يتم العثور على الدخل. | Gelir bulunamadı. | Einnahme nicht gefunden. | Revenu introuvable. | 未找到收入记录。 | 収入が見つかりません。 | 수입 내역을 찾을 수 없습니다.
وارد کردن اطلاعات قدیمی از فایل‌های JSON انجام نشد؛ هیچ بخشی از واردسازی ناقص ذخیره نشده است.\nجزئیات خطا: {} | Importing legacy data from JSON files failed; no incomplete import was saved.\nError details: {} | فشل استيراد البيانات القديمة من ملفات JSON؛ لم يتم حفظ أي استيراد غير مكتمل.\nتفاصيل الخطأ: {} | Eski JSON verilerinin içe aktarılması başarısız oldu; eksik içe aktarma kaydedilmedi.\nHata ayrıntıları: {} | Der Import alter JSON-Daten ist fehlgeschlagen; es wurden keine unvollständigen Daten gespeichert.\nFehlerdetails: {} | L’importation des anciennes données JSON a échoué ; aucune importation incomplète n’a été enregistrée.\nDétails de l’erreur : {} | 从旧 JSON 文件导入数据失败；未保存任何不完整的导入内容。\n错误详情：{} | 古い JSON ファイルからのデータのインポートに失敗しました。不完全なデータは保存されていません。\nエラーの詳細：{} | 이전 JSON 데이터 가져오기에 실패했습니다. 불완전한 가져오기는 저장되지 않았습니다.\n오류 세부정보: {}
این منبع درآمد در {} درآمد استفاده شده است.\nابتدا این درآمدها به «سایر» منتقل می‌شوند.\nادامه می‌دهید؟ | This income source is used in {} income entries.\nThese entries will first be moved to “Other”.\nContinue? | يُستخدم مصدر الدخل هذا في {} من قيود الدخل.\nسيتم نقل هذه القيود أولاً إلى «أخرى».\nهل تريد المتابعة؟ | Bu gelir kaynağı {} gelir kaydında kullanılıyor.\nBu kayıtlar önce “Diğer” kategorisine taşınacak.\nDevam edilsin mi? | Diese Einnahmequelle wird in {} Einnahmen verwendet.\nDiese Einträge werden zuerst zu „Sonstige“ verschoben.\nFortfahren? | Cette source de revenus est utilisée dans {} écritures.\nCes écritures seront d’abord transférées vers « Autre ».\nContinuer ? | 此收入来源用于 {} 条收入记录。\n这些记录将先转移到“其他”。\n是否继续？ | この収入源は {} 件の収入記録で使用されています。\nこれらの記録は先に「その他」へ移動されます。\n続行しますか？ | 이 수입 출처는 {}개의 수입 항목에서 사용 중입니다.\n해당 항목은 먼저 “기타”로 이동됩니다.\n계속하시겠습니까?
راهنما | Help | مساعدة | Yardım | Hilfe | Aide | 帮助 | ヘルプ | 도움말
گزارش خطاها | Error Logs | سجلات الأخطاء | Hata kayıtları | Fehlerprotokolle | Journaux d’erreurs | 错误日志 | エラーログ | 오류 로그
برای این حساب بدهیِ تسویه‌نشده‌ای وجود ندارد. | There is no outstanding debt for this account. | لا توجد ديون مستحقة غير مسددة لهذا الحساب. | Bu hesap için ödenmemiş borç bulunmuyor. | Für dieses Konto bestehen keine offenen Schulden. | Aucun impayé n’est dû pour ce compte. | 此账户没有未结清的欠款。 | この口座に未精算の未払い金はありません。 | 이 계정에는 미결제 부채가 없습니다.
سال یا ماه معتبر نیست. | Invalid year or month. | السنة أو الشهر غير صالح. | Yıl veya ay geçersiz. | Jahr oder Monat ist ungültig. | Année ou mois invalide. | 年份或月份无效。 | 年または月が無効です。 | 연도 또는 월이 올바르지 않습니다.
تنظیمات پیشرفته ساختمان | Advanced Building Settings | إعدادات المبنى المتقدمة | Gelişmiş Bina Ayarları | Erweiterte Gebäudeeinstellungen | Paramètres avancés du bâtiment | 高级楼宇设置 | 建物の詳細設定 | 고급 건물 설정
درآمد متفرقه از {} | Miscellaneous income from {} | إيرادات متنوعة من {} | {} kaynaklı diğer gelir | Sonstige Einnahmen von {} | Revenus divers de {} | 来自 {} 的其他收入 | {} からのその他の収入 | {}에서 발생한 기타 수입
عادی (Normal) | Normal | عادي | Normal | Normal | Normal | 普通 | 標準 | 보통
بزرگ (Large) | Large | كبير | Büyük | Groß | Grand | 大 | 大 | 크게
روشن | Light | فاتح | Açık | Hell | Clair | 浅色 | ライト | 밝게
تیره | Dark | داكن | Koyu | Dunkel | Sombre | 深色 | ダーク | 어둡게
از ابتدای همان ماه؛ دیگر شارژ نگیرد | From the beginning of that month; no further charge | من بداية الشهر نفسه؛ لا تُفرض رسوم بعد ذلك | Aynı ayın başından itibaren; artık aidat alınmasın | Ab Monatsbeginn; keine weiteren Gebühren | Dès le début du mois ; ne plus facturer | 从该月初开始，不再收取费用 | その月の初めから請求しない | 해당 월 초부터 더 이상 부과하지 않음
تا پایان همین ماه شارژ شود؛ از ماه بعد متوقف شود | Charge through this month; stop from next month | تُفرض الرسوم حتى نهاية هذا الشهر؛ وتتوقف من الشهر التالي | Bu ayın sonuna kadar aidat alınsın; gelecek aydan itibaren durdurulsun | Bis Monatsende berechnen; ab dem Folgemonat stoppen | Facturer jusqu’à la fin du mois, puis arrêter le mois suivant | 收取至本月底；从下个月起停止 | 今月末まで請求し、翌月から停止 | 이번 달 말까지 부과하고 다음 달부터 중단
مبلغ نمی‌تواند منفی باشد. | Amount cannot be negative. | لا يمكن أن يكون المبلغ سالبًا. | Tutar negatif olamaz. | Der Betrag darf nicht negativ sein. | Le montant ne peut pas être négatif. | 金额不能为负数。 | 金額を負にすることはできません。 | 금액은 음수일 수 없습니다.
ترتیب پیش‌فرض جدول‌ها در هر نوع خروجی را جداگانه انتخاب کنید. | Choose the default table order separately for each export type. | اختر ترتيب الجدول الافتراضي بشكل منفصل لكل نوع تصدير. | Her dışa aktarma türü için varsayılan tablo sırasını ayrı seçin. | Wählen Sie die Standardtabellenreihenfolge für jeden Exporttyp separat. | Choisissez séparément l’ordre par défaut des tableaux pour chaque type d’exportation. | 为每种导出类型分别选择默认表格顺序。 | 出力形式ごとに既定の表順を選択してください。 | 내보내기 유형별 기본 표 순서를 각각 선택하세요.
ذخیره کلیه تغییرات تنظیمات | Save All Settings | حفظ جميع الإعدادات | Tüm ayarları kaydet | Alle Einstellungen speichern | Enregistrer tous les paramètres | 保存所有设置 | すべての設定を保存 | 모든 설정 저장
ترتیب پیش‌فرض برنامه | Application Default Order | الترتيب الافتراضي للتطبيق | Uygulama Varsayılan Sırası | Standardreihenfolge der Anwendung | Ordre par défaut de l’application | 程序默认顺序 | アプリの既定順序 | 앱 기본 순서
گزارش چندماهه — خلاصه مالی | Multi-month report — Financial summary | تقرير عدة أشهر — الملخص المالي | Çok aylı rapor — Mali özet | Mehrmonatsbericht — Finanzübersicht | Rapport multi-mois — Résumé financier | 多月报告 — 财务摘要 | 複数月レポート — 財務概要 | 여러 달 보고서 — 재무 요약
گزارش چندماهه — روند ماهانه | Multi-month report — Monthly trend | تقرير عدة أشهر — الاتجاه الشهري | Çok aylı rapor — Aylık eğilim | Mehrmonatsbericht — Monatsverlauf | Rapport multi-mois — Tendance mensuelle | 多月报告 — 月度趋势 | 複数月レポート — 月別推移 | 여러 달 보고서 — 월별 추이
گزارش چندماهه — هزینه‌ها بر اساس دسته‌بندی | Multi-month report — Expenses by category | تقرير عدة أشهر — المصروفات حسب الفئة | Çok aylı rapor — Kategoriye göre giderler | Mehrmonatsbericht — Ausgaben nach Kategorie | Rapport multi-mois — Dépenses par catégorie | 多月报告 — 按类别统计费用 | 複数月レポート — カテゴリ別支出 | 여러 달 보고서 — 분류별 지출
گزارش چندماهه — دریافتی‌ها | Multi-month report — Receipts | تقرير عدة أشهر — المقبوضات | Çok aylı rapor — Tahsilatlar | Mehrmonatsbericht — Einnahmen | Rapport multi-mois — Encaissements | 多月报告 — 收款 | 複数月レポート — 受取 | 여러 달 보고서 — 수입액
گزارش چندماهه — هزینه‌ها | Multi-month report — Expenses | تقرير عدة أشهر — المصروفات | Çok aylı rapor — Giderler | Mehrmonatsbericht — Ausgaben | Rapport multi-mois — Dépenses | 多月报告 — 费用 | 複数月レポート — 支出 | 여러 달 보고서 — 지출
گزارش چندماهه — درآمدهای متفرقه | Multi-month report — Miscellaneous income | تقرير عدة أشهر — الإيرادات المتنوعة | Çok aylı rapor — Diğer gelirler | Mehrmonatsbericht — Sonstige Einnahmen | Rapport multi-mois — Revenus divers | 多月报告 — 其他收入 | 複数月レポート — その他の収入 | 여러 달 보고서 — 기타 수입
PDF ماهانه | Monthly PDF | PDF شهري | Aylık PDF | Monats-PDF | PDF mensuel | 月度 PDF | 月次 PDF | 월간 PDF
PDF سالانه | Annual PDF | PDF سنوي | Yıllık PDF | Jahres-PDF | PDF annuel | 年度 PDF | 年次 PDF | 연간 PDF
PDF بدهکاران | Debtors PDF | PDF المدينين | Borçlular PDF | Schuldner-PDF | PDF des débiteurs | 欠款人 PDF | 未払い者 PDF | 미납자 PDF
Excel سالانه | Annual Excel | Excel سنوي | Yıllık Excel | Jahres-Excel | Excel annuel | 年度 Excel | 年次 Excel | 연간 Excel
گزارش مالی چندماهه PDF | Multi-month Financial Report (PDF) | تقرير مالي لعدة أشهر PDF | Çok Aylı Mali Rapor (PDF) | Mehrmonatiger Finanzbericht (PDF) | Rapport financier sur plusieurs mois (PDF) | 多月财务报告（PDF） | 複数月財務レポート（PDF） | 여러 달 재무 보고서(PDF)
انتخاب ماه‌های گزارش | Select report months | اختر أشهر التقرير | Rapor aylarını seçin | Berichtsmonate auswählen | Sélectionner les mois du rapport | 选择报告月份 | レポート対象月を選択 | 보고서 월 선택
حداقل یک ماه را انتخاب کنید. | Select at least one month. | اختر شهراً واحداً على الأقل. | En az bir ay seçin. | Wählen Sie mindestens einen Monat aus. | Sélectionnez au moins un mois. | 请至少选择一个月份。 | 少なくとも1か月を選択してください。 | 최소 한 달을 선택하세요.
انتخاب همه | Select all | تحديد الكل | Tümünü seç | Alle auswählen | Tout sélectionner | 全选 | すべて選択 | 모두 선택
لغو انتخاب همه | Clear all | إلغاء تحديد الكل | Seçimi temizle | Auswahl aufheben | Tout désélectionner | 全部取消 | すべて解除 | 모두 선택 해제
سال گزارش | Report year | سنة التقرير | Rapor yılı | Berichtsjahr | Année du rapport | 报告年份 | レポート年 | 보고 연도
گزارش مالی ماه‌های انتخاب‌شده سال {} | Financial report for selected months of {} | التقرير المالي للأشهر المحددة من {} | {} yılının seçilen ayları için mali rapor | Finanzbericht für die ausgewählten Monate {} | Rapport financier pour les mois sélectionnés de {} | {}年所选月份的财务报告 | {}年の選択月の財務レポート | {}년 선택한 달의 재무 보고서
سایر | Other | أخرى | Diğer | Sonstige | Autre | 其他 | その他 | 기타
وارد کردن اطلاعات قدیمی از فایل‌های JSON انجام نشد؛ جزئیات خطا: {} | Failed to import legacy JSON data; details: {} | فشل استيراد بيانات JSON القديمة؛ التفاصيل: {} | Eski JSON verileri içe aktarılamadı; ayrıntılar: {} | Alte JSON-Daten konnten nicht importiert werden; Details: {} | Échec de l’importation des anciennes données JSON ; détails : {} | 导入旧 JSON 数据失败；详情：{} | 旧 JSON データのインポートに失敗しました。詳細：{} | 이전 JSON 데이터를 가져오지 못했습니다. 세부 정보: {}
مبلغ باید عدد صحیح باشد؛ اعشار مجاز نیست. | Amount must be a whole number; decimals are not allowed. | يجب أن يكون المبلغ عددًا صحيحًا؛ الكسور العشرية غير مسموح بها. | Tutar tam sayı olmalıdır; ondalık değerlere izin verilmez. | Der Betrag muss eine ganze Zahl sein; Dezimalstellen sind nicht zulässig. | Le montant doit être un nombre entier ; les décimales ne sont pas autorisées. | 金额必须为整数；不允许小数。 | 金額は整数である必要があります。小数は使用できません。 | 금액은 정수여야 하며 소수는 허용되지 않습니다.
هوش مصنوعی | AI assistant | مساعد الذكاء الاصطناعي | Yapay zekâ asistanı | KI-Assistent | Assistant IA | AI 助手 | AI アシスタント | AI 도우미
اتصال اختیاری به سرویس هوش مصنوعی | Optional AI service connection | اتصال اختياري بخدمة الذكاء الاصطناعي | İsteğe bağlı yapay zekâ hizmeti bağlantısı | Optionale Verbindung zum KI-Dienst | Connexion facultative au service d’IA | 可选 AI 服务连接 | 任意のAIサービス接続 | 선택적 AI 서비스 연결
فعال بودن دستیار (1=فعال، 0=خاموش) | Assistant enabled (1=On, 0=Off) | تفعيل المساعد (1=تشغيل، 0=إيقاف) | Asistan etkin (1=Açık, 0=Kapalı) | Assistent aktiviert (1=Ein, 0=Aus) | Assistant activé (1=Oui, 0=Non) | 启用助手（1=开，0=关） | アシスタント有効（1=オン、0=オフ） | 도우미 사용 (1=켜기, 0=끄기)
نوع سرویس (api یا local) | Service type (api or local) | نوع الخدمة (api أو local) | Hizmet türü (api veya local) | Diensttyp (api oder local) | Type de service (api ou local) | 服务类型（api 或 local） | サービス種別（api または local） | 서비스 유형 (api 또는 local)
آدرس سرویس (Endpoint) | Service address (Endpoint) | عنوان الخدمة (Endpoint) | Hizmet adresi (Endpoint) | Dienstadresse (Endpoint) | Adresse du service (Endpoint) | 服务地址（Endpoint） | サービスアドレス（Endpoint） | 서비스 주소 (Endpoint)
نام مدل (Model) | Model name | اسم النموذج | Model adı | Modellname | Nom du modèle | 模型名称 | モデル名 | 모델 이름
کلید API | API key | مفتاح API | API anahtarı | API-Schlüssel | Clé API | API 密钥 | APIキー | API 키
مدل محلی باید API سازگار با OpenAI ارائه کند؛ نمونه Ollama: http://127.0.0.1:11434/v1 . کلید API در دیتابیس محلی ذخیره می‌شود و رمزنگاری نشده است. هیچ داده‌ای بدون ارسال صریح پیام به سرویس فرستاده نمی‌شود. | A local model must expose an OpenAI-compatible API; Ollama example: http://127.0.0.1:11434/v1. The API key is stored unencrypted in the local database. No data is sent unless you explicitly submit a message. | يجب أن يوفر النموذج المحلي واجهة API متوافقة مع OpenAI؛ مثال Ollama: http://127.0.0.1:11434/v1. يُخزَّن مفتاح API دون تشفير في قاعدة البيانات المحلية. لا تُرسل أي بيانات ما لم ترسل رسالة صراحةً. | Yerel model, OpenAI uyumlu bir API sunmalıdır; Ollama örneği: http://127.0.0.1:11434/v1. API anahtarı yerel veritabanında şifrelenmeden saklanır. Siz açıkça mesaj göndermedikçe hiçbir veri gönderilmez. | Ein lokales Modell muss eine OpenAI-kompatible API bereitstellen; Ollama-Beispiel: http://127.0.0.1:11434/v1. Der API-Schlüssel wird unverschlüsselt in der lokalen Datenbank gespeichert. Daten werden nur gesendet, wenn Sie ausdrücklich eine Nachricht absenden. | Un modèle local doit fournir une API compatible avec OpenAI ; exemple Ollama : http://127.0.0.1:11434/v1. La clé API est stockée sans chiffrement dans la base locale. Aucune donnée n’est envoyée sans envoi explicite d’un message. | 本地模型必须提供兼容 OpenAI 的 API；Ollama 示例：http://127.0.0.1:11434/v1。API 密钥以未加密形式保存在本地数据库中。只有明确发送消息时才会发送数据。 | ローカルモデルはOpenAI互換APIを提供する必要があります。Ollamaの例：http://127.0.0.1:11434/v1。APIキーはローカルデータベースに暗号化せず保存されます。メッセージを明示的に送信しない限り、データは送信されません。 | 로컬 모델은 OpenAI 호환 API를 제공해야 합니다. Ollama 예시: http://127.0.0.1:11434/v1. API 키는 로컬 데이터베이스에 암호화되지 않은 상태로 저장됩니다. 메시지를 명시적으로 보내지 않는 한 데이터는 전송되지 않습니다.
گفت‌وگو با دستیار | Chat with assistant | محادثة مع المساعد | Asistanla sohbet | Chat mit dem Assistenten | Discussion avec l’assistant | 与助手聊天 | アシスタントとチャット | 도우미와 대화
ابتدا دستیار را فعال و تنظیمات را ذخیره کنید. | Enable the assistant and save settings first. | فعّل المساعد واحفظ الإعدادات أولاً. | Önce asistanı etkinleştirip ayarları kaydedin. | Aktivieren Sie zuerst den Assistenten und speichern Sie die Einstellungen. | Activez d’abord l’assistant et enregistrez les paramètres. | 请先启用助手并保存设置。 | まずアシスタントを有効にして設定を保存してください。 | 먼저 도우미를 활성화하고 설정을 저장하세요.
ابتدا دستیار هوش مصنوعی را فعال و تنظیمات را ذخیره کنید. | Enable the AI assistant and save settings first. | فعّل مساعد الذكاء الاصطناعي واحفظ الإعدادات أولاً. | Önce yapay zekâ asistanını etkinleştirip ayarları kaydedin. | Aktivieren Sie zuerst den KI-Assistenten und speichern Sie die Einstellungen. | Activez d’abord l’assistant IA et enregistrez les paramètres. | 请先启用 AI 助手并保存设置。 | まずAIアシスタントを有効にして設定を保存してください。 | 먼저 AI 도우미를 활성화하고 설정을 저장하세요.
ابتدا پیام خود را بنویسید. | Write a message first. | اكتب رسالتك أولاً. | Önce mesajınızı yazın. | Schreiben Sie zuerst eine Nachricht. | Rédigez d’abord un message. | 请先输入消息。 | 先にメッセージを入力してください。 | 먼저 메시지를 입력하세요.
پیام طولانی است؛ حداکثر ۱۲۰۰۰ نویسه مجاز است. | Message is too long; the maximum is 12,000 characters. | الرسالة طويلة جدًا؛ الحد الأقصى 12000 حرف. | Mesaj çok uzun; en fazla 12.000 karakter olabilir. | Die Nachricht ist zu lang; maximal 12.000 Zeichen. | Message trop longue ; 12 000 caractères maximum. | 消息过长；最多 12,000 个字符。 | メッセージが長すぎます。最大12,000文字です。 | 메시지가 너무 깁니다. 최대 12,000자입니다.
در حال دریافت پاسخ... | Waiting for response... | جارٍ انتظار الرد... | Yanıt bekleniyor... | Antwort wird empfangen... | Réception de la réponse... | 正在等待回复... | 応答を待っています... | 응답을 기다리는 중...
ارتباط با سرویس ناموفق بود. | Could not connect to the service. | تعذر الاتصال بالخدمة. | Hizmete bağlanılamadı. | Verbindung zum Dienst fehlgeschlagen. | Connexion au service impossible. | 无法连接服务。 | サービスに接続できませんでした。 | 서비스에 연결하지 못했습니다.
پاسخ دریافت شد. | Response received. | تم استلام الرد. | Yanıt alındı. | Antwort empfangen. | Réponse reçue. | 已收到回复。 | 応答を受信しました。 | 응답을 받았습니다.
اتصال موفق بود. | Connection successful. | تم الاتصال بنجاح. | Bağlantı başarılı. | Verbindung erfolgreich. | Connexion réussie. | 连接成功。 | 接続に成功しました。 | 연결에 성공했습니다.
آزمایش اتصال | Test connection | اختبار الاتصال | Bağlantıyı test et | Verbindung testen | Tester la connexion | 测试连接 | 接続テスト | 연결 테스트
ارسال پیام | Send message | إرسال الرسالة | Mesaj gönder | Nachricht senden | Envoyer le message | 发送消息 | メッセージを送信 | 메시지 보내기
پاک کردن گفت‌وگو | Clear conversation | مسح المحادثة | Sohbeti temizle | Unterhaltung löschen | Effacer la conversation | 清除对话 | 会話をクリア | 대화 지우기
گفت‌وگو پاک شد. | Conversation cleared. | تم مسح المحادثة. | Sohbet temizlendi. | Unterhaltung gelöscht. | Conversation effacée. | 对话已清除。 | 会話をクリアしました。 | 대화가 지워졌습니다.
شما | You | أنت | Siz | Sie | Vous | 你 | あなた | 사용자
دستیار | Assistant | المساعد | Asistan | Assistent | Assistant | 助手 | アシスタント | 도우미
مدل محلی باید API سازگار با OpenAI ارائه کند؛ نمونه Ollama: http://127.0.0.1:11434/v1 . کلید API فقط تا زمان بازبودن برنامه در حافظه نگهداری می‌شود و با بستن برنامه پاک می‌شود. هیچ داده‌ای بدون ارسال صریح پیام به سرویس فرستاده نمی‌شود. | A local model must expose an OpenAI-compatible API; Ollama example: http://127.0.0.1:11434/v1. The API key is kept only in memory while the app is open and is cleared when it closes. No data is sent unless you explicitly submit a message. | يجب أن يوفر النموذج المحلي واجهة API متوافقة مع OpenAI؛ مثال Ollama: http://127.0.0.1:11434/v1. يُحتفظ بمفتاح API في الذاكرة فقط أثناء تشغيل التطبيق ويُمسح عند إغلاقه. لا تُرسل أي بيانات ما لم ترسل رسالة صراحةً. | Yerel model, OpenAI uyumlu bir API sunmalıdır; Ollama örneği: http://127.0.0.1:11434/v1. API anahtarı yalnızca uygulama açıkken bellekte tutulur ve kapatıldığında silinir. Siz açıkça mesaj göndermedikçe hiçbir veri gönderilmez. | Ein lokales Modell muss eine OpenAI-kompatible API bereitstellen; Ollama-Beispiel: http://127.0.0.1:11434/v1. Der API-Schlüssel bleibt nur während der Laufzeit im Arbeitsspeicher und wird beim Schließen gelöscht. Daten werden nur gesendet, wenn Sie ausdrücklich eine Nachricht absenden. | Un modèle local doit fournir une API compatible avec OpenAI ; exemple Ollama : http://127.0.0.1:11434/v1. La clé API reste uniquement en mémoire pendant l’exécution et est effacée à la fermeture. Aucune donnée n’est envoyée sans envoi explicite d’un message. | 本地模型必须提供兼容 OpenAI 的 API；Ollama 示例：http://127.0.0.1:11434/v1。API 密钥仅在应用运行期间保存在内存中，关闭应用时清除。只有明确发送消息时才会发送数据。 | ローカルモデルはOpenAI互換APIを提供する必要があります。Ollamaの例：http://127.0.0.1:11434/v1。APIキーはアプリ起動中のみメモリに保持され、終了時に消去されます。メッセージを明示的に送信しない限り、データは送信されません。 | 로컬 모델은 OpenAI 호환 API를 제공해야 합니다. Ollama 예시: http://127.0.0.1:11434/v1. API 키는 앱이 실행 중일 때만 메모리에 보관되며 종료 시 삭제됩니다. 메시지를 명시적으로 보내지 않는 한 데이터는 전송되지 않습니다.
""" + r"""

برای مشاهده‌ی توضیحات هر قسمت، روی عنوان آن کلیک کنید. | Click a section title to view its instructions. | انقر على عنوان القسم لعرض التعليمات. | Bölüm açıklamaları için başlığa tıklayın. | Klicken Sie auf einen Abschnittstitel. | Cliquez sur un titre de section. | 点击章节标题查看说明。 | 見出しをクリックして説明を表示します。 | 섹션 제목을 클릭해 안내를 확인하세요.
شروع سریع و آشنایی با محیط برنامه | Quick start and overview | البدء السريع ونظرة عامة | Hızlı başlangıç ve genel bakış | Schnellstart und Übersicht | Démarrage rapide et aperçu | 快速开始与概览 | クイックスタートと概要 | 빠른 시작 및 개요
پس از اجرای برنامه، صفحه‌ی اصلی نمای کلی ساختمان و وضعیت مالی را نشان می‌دهد. برای دیدن اطلاعات یک ماه، سال موردنظر را انتخاب کنید و روی کارت همان ماه بزنید. در صفحه‌ی ماهانه، زبانه‌های خلاصه مالی، شارژ و پرداختی‌ها، هزینه‌ها و درآمدهای متفرقه در دسترس هستند. | The home page shows the building and financial overview. Select a year and month to view its details. Monthly tabs include the financial summary, charges and contributions, expenses, and miscellaneous income. | تعرض الصفحة الرئيسية نظرة عامة على المبنى والوضع المالي. اختر السنة والشهر لعرض التفاصيل. تتضمن علامات التبويب الملخص المالي والرسوم والمساهمات والمصروفات والإيرادات المتنوعة. | Ana sayfa bina ve mali durum özetini gösterir. Ayrıntılar için yıl ve ayı seçin. Aylık sekmelerde mali özet, aidatlar, ödemeler, giderler ve diğer gelirler bulunur. | Die Startseite zeigt die Gebäude- und Finanzübersicht. Wählen Sie Jahr und Monat für Details. Monatsregister enthalten Finanzübersicht, Gebühren, Beiträge, Ausgaben und sonstige Einnahmen. | L’accueil présente l’aperçu du bâtiment et des finances. Choisissez une année et un mois pour les détails. Les onglets mensuels regroupent le résumé financier, les charges, les paiements, les dépenses et les revenus divers. | 主页显示楼宇和财务概览。选择年份和月份查看详情。月度选项卡包括财务摘要、费用与缴款、支出和其他收入。 | ホーム画面には建物と財務の概要が表示されます。詳細には年と月を選択します。月次タブには財務概要、管理費・拠出金、経費、その他の収入があります。 | 홈 화면에는 건물 및 재무 개요가 표시됩니다. 자세한 내용은 연도와 월을 선택하세요. 월별 탭에는 재무 요약, 관리비 및 분담금, 지출, 기타 수입이 있습니다.
از منوی اصلی وارد «مدیریت واحدها» شوید. با گزینه‌ی «افزودن واحد» شماره واحد، طبقه، اطلاعات مالک و در صورت وجود مستأجر را ثبت کنید. برای تغییر اطلاعات، واحد را انتخاب و «ویرایش واحد» را بزنید. اگر واحد سابقه‌ی مالی داشته باشد، برای حفظ تاریخچه به‌جای حذف کامل غیرفعال می‌شود. واحدهای غیرفعال را می‌توانید با گزینه‌ی نمایش واحدهای غیرفعال ببینید. | Open Manage Units from the main menu. Add the unit number, floor, owner, and tenant if applicable. Select a unit and choose Edit to change its details. Units with financial history are deactivated rather than deleted to preserve records. Use Show Inactive Units to view them. | افتح إدارة الوحدات من القائمة الرئيسية. أضف رقم الوحدة والطابق وبيانات المالك والمستأجر إن وجد. اختر الوحدة ثم تعديل لتغيير بياناتها. تُعطّل الوحدات ذات السجل المالي بدلاً من حذفها للحفاظ على السجلات. | Ana menüden Daireleri Yönet bölümünü açın. Daire numarası, kat, malik ve varsa kiracı bilgilerini ekleyin. Düzenlemek için daireyi seçin. Mali geçmişi olan daireler kayıtları korumak için silinmek yerine devre dışı bırakılır. | Öffnen Sie Einheiten verwalten im Hauptmenü. Erfassen Sie Nummer, Etage, Eigentümer und gegebenenfalls Mieter. Wählen Sie zum Bearbeiten die Einheit aus. Einheiten mit Finanzhistorie werden zur Erhaltung der Daten deaktiviert statt gelöscht. | Ouvrez Gérer les logements dans le menu principal. Saisissez le numéro, l’étage, le propriétaire et, le cas échéant, le locataire. Sélectionnez un logement pour le modifier. Ceux qui ont un historique financier sont désactivés plutôt que supprimés. | 从主菜单打开管理单元。输入单元编号、楼层、业主以及租户信息。选择单元即可编辑。有财务记录的单元会停用而不是删除，以保留历史记录。 | メインメニューから部屋の管理を開きます。部屋番号、階、所有者、必要に応じて賃借人を登録します。部屋を選択して編集できます。会計履歴のある部屋は履歴を保つため削除せず無効化します。 | 메인 메뉴에서 세대 관리를 여세요. 세대 번호, 층, 소유자 및 필요한 경우 임차인 정보를 입력하세요. 세대를 선택해 수정할 수 있습니다. 재무 기록이 있는 세대는 기록 보존을 위해 삭제하지 않고 비활성화합니다.
تعیین شارژ و مبلغ پرداختی هر واحد | Set charges and contributions | تحديد الرسوم والمساهمات لكل وحدة | Daire aidat ve katkı tutarlarını belirleyin | Gebühren und Beiträge je Einheit festlegen | Définir les charges et contributions par logement | 设置各单元费用和缴款 | 各部屋の管理費・拠出額を設定 | 세대별 관리비 및 분담금 설정
در صفحه‌ی ماهانه و زبانه‌ی خلاصه مالی، مبلغ پیش‌فرض شارژ هر واحد را وارد و ذخیره کنید. در صورت نیاز می‌توانید مبلغ را تا پایان سال اعمال کنید یا برای واحدهای مختلف مبلغ جداگانه تعیین کنید. اگر حساب دوم فعال باشد، تنظیمات آن نیز جداگانه نمایش داده می‌شود. | In the monthly Financial Summary tab, enter and save the default charge per unit. You can apply it through the end of the year or set different amounts for individual units. If the second account is enabled, its settings appear separately. | في علامة تبويب الملخص المالي الشهري، أدخل الرسوم الافتراضية لكل وحدة واحفظها. يمكنك تطبيقها حتى نهاية السنة أو تحديد مبالغ مختلفة للوحدات. عند تفعيل الحساب الثاني تظهر إعداداته بشكل منفصل. | Aylık Mali Özet sekmesinde daire başına varsayılan aidatı girip kaydedin. Yıl sonuna kadar uygulayabilir veya dairelere ayrı tutarlar belirleyebilirsiniz. İkinci hesap etkinse ayarları ayrıca gösterilir. | Geben Sie im monatlichen Finanzübersicht-Register die Standardgebühr je Einheit ein und speichern Sie sie. Sie können sie bis Jahresende anwenden oder individuelle Beträge festlegen. Bei aktiviertem zweitem Konto werden dessen Einstellungen separat angezeigt. | Dans l’onglet Résumé financier mensuel, saisissez et enregistrez la charge par défaut par logement. Vous pouvez l’appliquer jusqu’à la fin de l’année ou définir des montants distincts. Si le deuxième compte est activé, ses paramètres s’affichent séparément. | 在月度财务摘要选项卡中输入并保存每个单元的默认费用。可应用至年末，也可为各单元设置不同金额。启用第二账户后，其设置会单独显示。 | 月次の財務概要タブで部屋ごとの標準管理費を入力して保存します。年末まで適用するか、部屋ごとに異なる金額を設定できます。第2口座が有効な場合、その設定も別に表示されます。 | 월간 재무 요약 탭에서 세대별 기본 관리비를 입력하고 저장하세요. 연말까지 적용하거나 세대별로 다른 금액을 설정할 수 있습니다. 두 번째 계정이 활성화되면 해당 설정도 별도로 표시됩니다.
ثبت واریزی‌ها و پرداخت‌های واحدها | Record unit payments | تسجيل مدفوعات الوحدات | Daire ödemelerini kaydedin | Zahlungen der Einheiten erfassen | Enregistrer les paiements des logements | 记录单元付款 | 部屋の入金を登録 | 세대 납부 등록
در زبانه‌ی «شارژ و پرداختی‌ها»، گزینه‌ی «ثبت پرداخت جدید» را انتخاب کنید. سپس واحد، نوع پرداخت، مبلغ، تاریخ و توضیحات را وارد کنید. برای اصلاح یا حذف یک رکورد، ابتدا آن را از جدول انتخاب کنید و گزینه‌ی مربوط را بزنید. با انتخاب یک ردیف می‌توانید رسید پرداخت آن را نیز تهیه کنید. مبلغ صفر هم برای ثبت پرداخت قابل استفاده است. | In Charges & Contributions, choose Add Payment. Enter the unit, payment type, amount, date, and notes. Select a table row to edit, delete, or create its receipt. Zero is also an accepted payment amount. | في الرسوم والمساهمات، اختر إضافة دفعة. أدخل الوحدة ونوع الدفع والمبلغ والتاريخ والملاحظات. حدد صفاً لتعديله أو حذفه أو إنشاء إيصال له. يمكن أيضاً تسجيل مبلغ صفر. | Aidat ve Katkılar sekmesinde Yeni Ödeme Ekle'yi seçin. Daire, ödeme türü, tutar, tarih ve notları girin. Düzenlemek, silmek veya makbuz oluşturmak için tablodan satırı seçin. Sıfır tutar da kaydedilebilir. | Wählen Sie unter Gebühren & Beiträge die Option Zahlung hinzufügen. Geben Sie Einheit, Zahlungsart, Betrag, Datum und Notizen ein. Wählen Sie eine Tabellenzeile zum Bearbeiten, Löschen oder Erstellen eines Belegs. Auch null ist zulässig. | Dans Charges et contributions, choisissez Ajouter un paiement. Saisissez le logement, le type, le montant, la date et les notes. Sélectionnez une ligne pour la modifier, la supprimer ou créer un reçu. Le montant zéro est également accepté. | 在费用与缴款中选择新增付款，输入单元、付款类型、金额、日期和备注。选择表格行即可编辑、删除或生成收据。金额也可以为零。 | 管理費と拠出金で「支払いを追加」を選択します。部屋、支払種別、金額、日付、メモを入力します。行を選択すると編集・削除・領収書作成ができます。金額0も登録できます。 | 관리비 및 분담금에서 새 납부 등록을 선택하세요. 세대, 납부 유형, 금액, 날짜 및 메모를 입력하세요. 표에서 행을 선택해 수정, 삭제 또는 영수증을 만들 수 있습니다. 0원도 등록할 수 있습니다.
ثبت و مدیریت هزینه‌ها | Record and manage expenses | تسجيل المصروفات وإدارتها | Giderleri kaydedin ve yönetin | Ausgaben erfassen und verwalten | Enregistrer et gérer les dépenses | 记录和管理费用 | 経費の登録と管理 | 지출 등록 및 관리
در زبانه‌ی «هزینه‌ها»، گزینه‌ی «ثبت هزینه جدید» را بزنید و عنوان، دسته‌بندی، مبلغ، تاریخ، حساب پرداخت‌کننده و توضیحات را وارد کنید. برای افزودن یا مدیریت دسته‌بندی‌ها از گزینه‌ی «دسته‌بندی‌ها» استفاده کنید. هزینه‌های ثبت‌شده در جدول همان ماه نمایش داده می‌شوند. | In Expenses, choose Add Expense and enter the title, category, amount, date, paying account, and notes. Use Categories to manage expense categories. Recorded expenses appear in that month's table. | في المصروفات، اختر إضافة مصروف وأدخل العنوان والفئة والمبلغ والتاريخ والحساب الدافع والملاحظات. استخدم الفئات لإدارة تصنيفات المصروفات. تظهر المصروفات المسجلة في جدول الشهر. | Giderler sekmesinde Gider Ekle'yi seçin; başlık, kategori, tutar, tarih, ödeyen hesap ve notları girin. Kategorileri yönetmek için Kategoriler'i kullanın. Kayıtlar ilgili ayın tablosunda görünür. | Wählen Sie unter Ausgaben Ausgabe hinzufügen und geben Sie Titel, Kategorie, Betrag, Datum, zahlendes Konto und Notizen ein. Verwalten Sie Kategorien über Kategorien. Erfasste Ausgaben erscheinen in der Monatstabelle. | Dans Dépenses, choisissez Ajouter une dépense et saisissez le titre, la catégorie, le montant, la date, le compte payeur et les notes. Gérez les catégories dans Catégories. Les dépenses apparaissent dans le tableau du mois. | 在费用中选择新增费用，输入标题、类别、金额、日期、付款账户和备注。使用类别管理费用分类。记录会显示在当月表格中。 | 経費で「経費を追加」を選び、タイトル、カテゴリ、金額、日付、支払口座、メモを入力します。カテゴリから分類を管理できます。登録した経費は当月の表に表示されます。 | 지출 메뉴에서 새 지출 등록을 선택하고 제목, 분류, 금액, 날짜, 결제 계좌 및 메모를 입력하세요. 분류 메뉴에서 지출 분류를 관리할 수 있습니다. 등록된 지출은 해당 월 표에 표시됩니다.
ثبت درآمدهای متفرقه | Record miscellaneous income | تسجيل الإيرادات المتنوعة | Diğer gelirleri kaydedin | Sonstige Einnahmen erfassen | Enregistrer les revenus divers | 记录其他收入 | その他の収入を登録 | 기타 수입 등록
در زبانه‌ی «درآمدهای متفرقه»، گزینه‌ی «ثبت درآمد جدید» را انتخاب کنید. عنوان درآمد، مبلغ، تاریخ دریافت، منبع درآمد و حساب مقصد را مشخص کنید. این بخش برای درآمدهایی است که در قالب واریزی شارژ یا پرداختی واحدها ثبت نمی‌شوند. | In Miscellaneous Income, choose Add Income. Enter the income title, amount, received date, source, and destination account. Use this section for income that is not a unit charge or contribution payment. | في الإيرادات المتنوعة، اختر إضافة إيراد. أدخل العنوان والمبلغ وتاريخ الاستلام والمصدر والحساب المستلم. يُستخدم هذا القسم للإيرادات التي لا تُسجل كرسوم أو مساهمات للوحدات. | Diğer Gelirler sekmesinde Yeni Gelir Ekle'yi seçin. Gelir başlığı, tutar, tahsil tarihi, kaynak ve hedef hesabı girin. Bu bölüm daire aidatı veya katkı ödemesi olmayan gelirler içindir. | Wählen Sie unter Sonstige Einnahmen Einnahme hinzufügen. Geben Sie Titel, Betrag, Eingangsdatum, Quelle und Zielkonto ein. Dieser Bereich ist für Einnahmen außerhalb der Einheitengebühren und Beiträge vorgesehen. | Dans Revenus divers, choisissez Ajouter un revenu. Saisissez le titre, le montant, la date de réception, la source et le compte destinataire. Cette section concerne les revenus hors charges et contributions des logements. | 在其他收入中选择新增收入，输入收入标题、金额、收款日期、来源和目标账户。此处用于记录非单元费用或缴款类收入。 | その他の収入で「収入を追加」を選択し、タイトル、金額、受取日、収入元、入金口座を入力します。部屋の管理費・拠出金以外の収入に使用します。 | 기타 수입에서 새 수입 등록을 선택하고 수입 제목, 금액, 수령 날짜, 출처 및 입금 계좌를 입력하세요. 세대 관리비나 분담금이 아닌 수입에 사용합니다.
بررسی بدهکاران و مانده حساب | Review debtors and balances | مراجعة المدينين والأرصدة | Borçluları ve bakiyeleri inceleyin | Schuldner und Kontostände prüfen | Consulter les débiteurs et les soldes | 查看欠款和余额 | 未払いと残高を確認 | 미납자 및 잔액 확인
از بخش «بدهکاران» می‌توانید وضعیت واحدها را بررسی کنید؛ از جمله مبالغ پرداخت‌شده، سهم تعیین‌شده، بدهی یا بستانکاری ماه‌های قبل و مانده حساب. در صورت فعال بودن چندحسابی، نوع حساب را نیز انتخاب کنید. برای نگهداری یا چاپ فهرست بدهکاران، خروجی PDF همین بخش را تهیه کنید. | In Debtors, review each unit's payments, assigned share, previous debts or credits, and balance. Select an account when multi-account mode is enabled. Export this section to PDF to keep or print the debtor list. | في قسم المدينين، راجع مدفوعات كل وحدة والحصة المحددة والديون أو الأرصدة السابقة والرصيد الحالي. اختر الحساب عند تفعيل تعدد الحسابات. صدّر هذا القسم إلى PDF لحفظ قائمة المدينين أو طباعتها. | Borçlular bölümünde dairelerin ödemelerini, belirlenen payı, önceki borç veya alacakları ve bakiyeyi inceleyin. Çoklu hesap açıksa hesabı seçin. Listeyi saklamak veya yazdırmak için PDF çıktısı alın. | Prüfen Sie unter Schuldner Zahlungen, festgelegte Anteile, frühere Schulden oder Guthaben und den Kontostand jeder Einheit. Wählen Sie bei aktivierten Mehrfachkonten ein Konto. Exportieren Sie die Liste als PDF. | Dans Débiteurs, consultez les paiements, parts attribuées, dettes ou crédits antérieurs et le solde de chaque logement. Sélectionnez un compte si le mode multi-comptes est activé. Exportez la liste en PDF pour la conserver ou l’imprimer. | 在欠款人页面查看各单元付款、应分摊金额、以前月份的欠款或余额及当前余额。启用多账户时可选择账户。可导出 PDF 保存或打印欠款名单。 | 未払い画面で各部屋の支払額、割当額、過去の未払いや前払残高、現在の残高を確認できます。複数口座が有効な場合は口座を選択します。PDFに出力して保存・印刷できます。 | 미납자 메뉴에서 각 세대의 납부액, 배정 분담액, 이전 부채 또는 선납액 및 잔액을 확인하세요. 다중 계정이 활성화된 경우 계정을 선택할 수 있습니다. PDF로 내보내 보관하거나 인쇄하세요.
گزارش‌گیری PDF و Excel | PDF and Excel reports | تقارير PDF وExcel | PDF ve Excel raporları | PDF- und Excel-Berichte | Rapports PDF et Excel | PDF 和 Excel 报告 | PDF・Excel レポート | PDF 및 Excel 보고서
در صفحه‌ی اصلی، گزارش PDF سالانه و چندماهه و خروجی Excel سالانه در دسترس است. در خلاصه مالی هر ماه نیز می‌توانید گزارش PDF و فایل Excel همان ماه را بسازید. برای گزارش چندماهه، ماه‌های موردنظر را انتخاب کنید؛ بازه‌های انتخابی باید پیوسته باشند. گزارش PDF بدهکاران نیز از بخش بدهکاران قابل تهیه است. | The home page offers annual and multi-month PDF reports and an annual Excel export. The monthly financial summary can create a PDF and Excel file for that month. Select consecutive months for a multi-month report. A debtor PDF is also available in Debtors. | تتوفر في الصفحة الرئيسية تقارير PDF سنوية ومتعددة الأشهر وتصدير Excel سنوي. ويمكن إنشاء PDF وExcel للشهر من ملخصه المالي. اختر أشهرًا متتالية للتقرير متعدد الأشهر. كما يتوفر تقرير PDF للمدينين في قسمهم. | Ana sayfada yıllık ve çok aylı PDF raporları ile yıllık Excel çıktısı bulunur. Aylık mali özetten o aya ait PDF ve Excel oluşturabilirsiniz. Çok aylı rapor için ardışık ayları seçin. Borçlular bölümünden PDF alınabilir. | Auf der Startseite gibt es jährliche und mehrmonatige PDF-Berichte sowie einen jährlichen Excel-Export. Die monatliche Finanzübersicht erstellt PDF und Excel für den Monat. Wählen Sie für Mehrmonatsberichte zusammenhängende Monate. Ein Schuldner-PDF ist ebenfalls verfügbar. | L’accueil propose des rapports PDF annuels et sur plusieurs mois ainsi qu’un export Excel annuel. Le résumé mensuel permet de créer le PDF et l’Excel du mois. Pour un rapport multi-mois, sélectionnez des mois consécutifs. Un PDF des débiteurs est aussi disponible. | 主页提供年度和多月 PDF 报告及年度 Excel 导出。每月财务摘要也可生成当月 PDF 和 Excel。多月报告需选择连续月份。欠款人页面也可生成 PDF。 | ホーム画面では年次・複数月 PDF レポートと年次 Excel 出力を利用できます。月次財務概要から当月の PDF と Excel も作成できます。複数月レポートでは連続した月を選択します。未払い画面から PDF を作成できます。 | 홈 화면에서 연간 및 여러 달 PDF 보고서와 연간 Excel 내보내기를 사용할 수 있습니다. 월간 재무 요약에서 해당 월의 PDF와 Excel도 만들 수 있습니다. 여러 달 보고서는 연속된 달을 선택하세요. 미납자 메뉴에서도 PDF를 만들 수 있습니다.
تنظیمات برنامه | Application settings | إعدادات التطبيق | Uygulama ayarları | Programmeinstellungen | Paramètres de l’application | 应用程序设置 | アプリの設定 | 앱 설정
از منوی «تنظیمات» می‌توانید نام و مشخصات ساختمان، اطلاعات مدیر، موجودی اولیه حساب‌ها، اندازه قلم، پوسته روشن یا تیره، زبان رابط کاربری و فعال یا غیرفعال بودن حالت چندحسابی را تغییر دهید. تنظیمات ترتیب جدول‌های خروجی PDF و Excel نیز در همین بخش قرار دارد. پس از تغییر، «ذخیره کلیه تغییرات تنظیمات» را انتخاب کنید. | In Settings, change building details, manager information, opening account balances, font size, light or dark theme, interface language, and multi-account mode. PDF and Excel table-order settings are also here. Choose Save All Settings after making changes. | من الإعدادات يمكنك تغيير بيانات المبنى والمدير والأرصدة الافتتاحية وحجم الخط والمظهر الفاتح أو الداكن ولغة الواجهة ووضع الحسابات المتعددة. توجد هنا أيضاً إعدادات ترتيب جداول PDF وExcel. اختر حفظ جميع الإعدادات بعد التعديل. | Ayarlar bölümünde bina ve yönetici bilgilerini, açılış bakiyelerini, yazı boyutunu, açık/koyu temayı, arayüz dilini ve çoklu hesap modunu değiştirebilirsiniz. PDF ve Excel tablo sıralama ayarları da buradadır. Değişikliklerden sonra Tüm Ayarları Kaydet'i seçin. | Unter Einstellungen ändern Sie Gebäudedaten, Verwaltungsinformationen, Anfangssalden, Schriftgröße, helles oder dunkles Design, Sprache und Mehrkontenmodus. Auch die Tabellenreihenfolge für PDF und Excel wird hier festgelegt. Wählen Sie anschließend Alle Einstellungen speichern. | Dans Paramètres, modifiez les informations du bâtiment et du gestionnaire, les soldes initiaux, la taille de police, le thème clair ou sombre, la langue et le mode multi-comptes. L’ordre des tableaux PDF et Excel se règle également ici. Choisissez Enregistrer tous les paramètres. | 在设置中可更改楼宇信息、管理员资料、账户初始余额、字体大小、浅色或深色主题、界面语言及多账户模式。此处还可设置 PDF 和 Excel 表格顺序。修改后选择保存所有设置。 | 設定では建物情報、管理者情報、口座の初期残高、文字サイズ、ライト／ダークテーマ、表示言語、複数口座モードを変更できます。PDF・Excel表の順序も設定できます。変更後は「すべての設定を保存」を選択します。 | 설정에서 건물 정보, 관리자 정보, 계정 초기 잔액, 글꼴 크기, 라이트/다크 테마, 인터페이스 언어 및 다중 계정 모드를 변경할 수 있습니다. PDF 및 Excel 표 순서도 설정할 수 있습니다. 변경 후 모든 설정 저장을 선택하세요.
پشتیبان‌گیری و بازیابی اطلاعات | Back up and restore data | نسخ البيانات واستعادتها | Verileri yedekleme ve geri yükleme | Daten sichern und wiederherstellen | Sauvegarder et restaurer les données | 备份和恢复数据 | データのバックアップと復元 | 데이터 백업 및 복원
برای تهیه نسخه پشتیبان، از منوی «پرونده» گزینه‌ی «پشتیبان‌گیری» را انتخاب و محل ذخیره فایل را مشخص کنید. برای برگرداندن اطلاعات، «بازیابی پشتیبان» را بزنید و فایل پشتیبان را انتخاب کنید؛ توجه داشته باشید که بازیابی، اطلاعات فعلی را با اطلاعات فایل پشتیبان جایگزین می‌کند. برنامه هنگام خروج نیز پشتیبان‌گیری خودکار انجام می‌دهد. بهتر است نسخه‌های پشتیبان را در محل دیگری هم نگه دارید. | To back up, choose Backup from the File menu and select a destination. To restore, choose Restore Backup and select the file; this replaces current data with the backup. The app also backs up automatically on exit. Keep additional copies in another location. | لإنشاء نسخة احتياطية، اختر النسخ الاحتياطي من قائمة الملف وحدد مكان الحفظ. للاستعادة، اختر استعادة النسخة وحدد الملف؛ سيؤدي ذلك إلى استبدال البيانات الحالية. ينشئ التطبيق نسخة تلقائية عند الخروج أيضاً. احتفظ بنسخ إضافية في مكان آخر. | Yedek almak için Dosya menüsünden Yedekleme'yi seçip konumu belirleyin. Geri yüklemek için Yedeği Geri Yükle'yi seçin; bu işlem mevcut verileri yedekle değiştirir. Uygulama çıkışta otomatik yedek de alır. Ek kopyaları başka bir yerde saklayın. | Wählen Sie zum Sichern im Menü Datei die Option Sicherung und einen Speicherort. Zum Wiederherstellen wählen Sie Sicherung wiederherstellen und die Datei; aktuelle Daten werden ersetzt. Beim Beenden wird ebenfalls automatisch gesichert. Bewahren Sie zusätzliche Kopien an einem anderen Ort auf. | Pour sauvegarder, choisissez Sauvegarde dans le menu Fichier et indiquez un emplacement. Pour restaurer, choisissez Restaurer une sauvegarde ; les données actuelles seront remplacées. L’application effectue aussi une sauvegarde à la fermeture. Conservez des copies ailleurs. | 备份时从文件菜单选择备份并指定位置。恢复时选择恢复备份并选取文件；当前数据将被备份替换。应用程序退出时也会自动备份。建议在其他位置保留副本。 | バックアップするにはファイルメニューからバックアップを選び、保存先を指定します。復元ではバックアップファイルを選択し、現在のデータを置き換えます。終了時にも自動バックアップします。別の場所にもコピーを保管してください。 | 백업하려면 파일 메뉴에서 백업을 선택하고 저장 위치를 지정하세요. 복원하려면 백업 복원을 선택하세요. 현재 데이터가 백업 데이터로 교체됩니다. 앱 종료 시 자동 백업도 수행합니다. 다른 위치에도 사본을 보관하세요.
سؤالات رایج | Frequently asked questions | الأسئلة الشائعة | Sık sorulan sorular | Häufig gestellte Fragen | Questions fréquentes | 常见问题 | よくある質問 | 자주 묻는 질문
• آیا برای استفاده از برنامه اینترنت لازم است؟ خیر؛ برنامه برای استفاده‌ی عادی آفلاین است.\n• اطلاعات کجا ذخیره می‌شوند؟ به‌صورت محلی در پوشه‌ی داده‌های BuildingManager در پروفایل کاربر ویندوز.\n• اگر اشتباهاً اطلاعاتی را حذف یا تغییر دادم چه کنم؟ در صورت داشتن فایل پشتیبان سالم، از گزینه‌ی بازیابی استفاده کنید.\n• چرا بعضی گزینه‌ها را نمی‌بینم؟ برخی گزینه‌ها، مانند حساب دوم، فقط در صورت فعال بودن حالت چندحسابی نمایش داده می‌شوند.\n• اگر برنامه خطا داد چه کنم؟ از منوی «راهنما» گزینه‌ی «گزارش خطاها» را باز کنید و متن گزارش را برای بررسی نگه دارید. | • Does the app require internet? No. Normal use is offline.\n• Where is data stored? Locally in the BuildingManagerData folder in your Windows user profile.\n• What if I change or delete data by mistake? Restore from a valid backup.\n• Why are some options hidden? Some options, such as the second account, appear only when multi-account mode is enabled.\n• What if an error occurs? Open Error Log from Help and keep the report for review. | • هل يحتاج التطبيق إلى الإنترنت؟ لا، يعمل في الاستخدام العادي دون اتصال.\n• أين تُحفظ البيانات؟ محلياً في مجلد BuildingManagerData ضمن ملف مستخدم Windows.\n• ماذا أفعل إذا حذفت أو غيّرت بيانات بالخطأ؟ استعد نسخة احتياطية سليمة.\n• لماذا لا تظهر بعض الخيارات؟ تظهر خيارات مثل الحساب الثاني عند تفعيل وضع الحسابات المتعددة فقط.\n• ماذا أفعل عند حدوث خطأ؟ افتح سجل الأخطاء من المساعدة واحتفظ بالتقرير للمراجعة. | • İnternet gerekir mi? Hayır, normal kullanım çevrimdışıdır.\n• Veriler nerede saklanır? Windows kullanıcı profilindeki BuildingManagerData klasöründe.\n• Yanlışlıkla veri değiştirir veya silersem? Sağlam bir yedekten geri yükleyin.\n• Bazı seçenekler neden görünmüyor? İkinci hesap gibi seçenekler yalnızca çoklu hesap modu açıkken görünür.\n• Hata olursa ne yapmalıyım? Yardım menüsünden Hata Günlüğü'nü açın ve raporu saklayın. | • Benötigt die Anwendung Internet? Nein, der normale Betrieb ist offline.\n• Wo werden Daten gespeichert? Lokal im Ordner BuildingManagerData Ihres Windows-Benutzerprofils.\n• Was tun bei versehentlicher Änderung oder Löschung? Stellen Sie eine gültige Sicherung wieder her.\n• Warum fehlen Optionen? Optionen wie das zweite Konto erscheinen nur im Mehrkontenmodus.\n• Was tun bei Fehlern? Öffnen Sie das Fehlerprotokoll unter Hilfe und bewahren Sie den Bericht auf. | • Internet requis ? Non, l’utilisation normale est hors ligne.\n• Où sont stockées les données ? Localement dans BuildingManagerData du profil utilisateur Windows.\n• Que faire après une modification ou suppression accidentelle ? Restaurez une sauvegarde valide.\n• Pourquoi certaines options manquent-elles ? Le deuxième compte apparaît uniquement en mode multi-comptes.\n• En cas d’erreur ? Ouvrez le journal des erreurs dans Aide et conservez le rapport. | • 是否需要互联网？不需要，日常使用可离线。\n• 数据保存在哪里？保存在 Windows 用户配置文件中的 BuildingManagerData 文件夹。\n• 误改或删除数据怎么办？从有效备份恢复。\n• 为什么有些选项不可见？第二账户等选项仅在启用多账户模式时显示。\n• 出错时怎么办？从帮助菜单打开错误日志并保存报告。 | • インターネットは必要ですか？通常の利用では不要です。\n• データはどこに保存されますか？Windowsユーザープロファイル内のBuildingManagerDataフォルダーです。\n• 誤って変更・削除した場合は？有効なバックアップから復元してください。\n• 一部の項目が表示されないのはなぜですか？第2口座などは複数口座モードでのみ表示されます。\n• エラー時は？ヘルプからエラーログを開き、レポートを保存してください。 | • 인터넷이 필요한가요? 일반적인 사용에는 필요하지 않으며 오프라인으로 작동합니다.\n• 데이터는 어디에 저장되나요? Windows 사용자 프로필의 BuildingManagerData 폴더에 저장됩니다.\n• 실수로 데이터를 변경하거나 삭제했다면? 정상 백업에서 복원하세요.\n• 일부 옵션이 보이지 않는 이유는? 두 번째 계정 등의 옵션은 다중 계정 모드에서만 표시됩니다.\n• 오류가 발생하면? 도움말에서 오류 로그를 열고 보고서를 보관하세요.

عملیات انجام نشد. لطفاً ورودی‌ها را بررسی کنید. | The operation could not be completed. Please check the input. | تعذر إكمال العملية. يرجى التحقق من المدخلات. | İşlem tamamlanamadı. Lütfen girdileri kontrol edin. | Der Vorgang konnte nicht abgeschlossen werden. Bitte prüfen Sie die Eingaben. | L’opération n’a pas pu aboutir. Vérifiez les données saisies. | 操作无法完成。请检查输入内容。 | 操作を完了できませんでした。入力内容を確認してください。 | 작업을 완료할 수 없습니다. 입력 내용을 확인하세요.
فایل دیتابیس قفل است. لطفاً برنامه‌های دیگر را ببندید. | The database is locked. Close other programs that may be using it. | قاعدة البيانات مقفلة. أغلق البرامج الأخرى التي قد تستخدمها. | Veritabanı kilitli. Dosyayı kullanan diğer programları kapatın. | Die Datenbank ist gesperrt. Schließen Sie andere Programme, die darauf zugreifen. | La base de données est verrouillée. Fermez les autres programmes qui l’utilisent. | 数据库已锁定。请关闭其他可能正在使用它的程序。 | データベースがロックされています。使用中の他のプログラムを閉じてください。 | 데이터베이스가 잠겨 있습니다. 사용 중인 다른 프로그램을 닫으세요.
فایل دیتابیس خراب است. از پشتیبان بازیابی کنید. | The database is damaged. Restore it from a backup. | قاعدة البيانات تالفة. استعدها من نسخة احتياطية. | Veritabanı bozuk. Bir yedekten geri yükleyin. | Die Datenbank ist beschädigt. Stellen Sie sie aus einer Sicherung wieder her. | La base de données est endommagée. Restaurez-la depuis une sauvegarde. | 数据库已损坏。请从备份恢复。 | データベースが破損しています。バックアップから復元してください。 | 데이터베이스가 손상되었습니다. 백업에서 복원하세요.
دسترسی به فایل دیتابیس ممکن نیست. | The database file cannot be accessed. | يتعذر الوصول إلى ملف قاعدة البيانات. | Veritabanı dosyasına erişilemiyor. | Auf die Datenbankdatei kann nicht zugegriffen werden. | Impossible d’accéder au fichier de base de données. | 无法访问数据库文件。 | データベースファイルにアクセスできません。 | 데이터베이스 파일에 접근할 수 없습니다.
خطایی در دسترسی به پایگاه داده رخ داد. گزارش خطاها را بررسی کنید. | A database error occurred. Check the error log. | حدث خطأ في قاعدة البيانات. راجع سجل الأخطاء. | Veritabanına erişirken hata oluştu. Hata günlüğünü kontrol edin. | Beim Zugriff auf die Datenbank ist ein Fehler aufgetreten. Prüfen Sie das Fehlerprotokoll. | Une erreur de base de données s’est produite. Consultez le journal des erreurs. | 访问数据库时发生错误。请查看错误日志。 | データベースへのアクセス中にエラーが発生しました。エラーログを確認してください。 | 데이터베이스 접근 중 오류가 발생했습니다. 오류 로그를 확인하세요.
اجازه دسترسی به فایل وجود ندارد. | Permission to access the file was denied. | لا توجد صلاحية للوصول إلى الملف. | Dosyaya erişim izni yok. | Keine Berechtigung für den Dateizugriff. | L’accès au fichier a été refusé. | 没有访问该文件的权限。 | ファイルへのアクセス権限がありません。 | 파일에 접근할 권한이 없습니다.
فایل موردنظر پیدا نشد. | The requested file was not found. | لم يتم العثور على الملف المطلوب. | İstenen dosya bulunamadı. | Die angeforderte Datei wurde nicht gefunden. | Le fichier demandé est introuvable. | 未找到所需文件。 | 指定されたファイルが見つかりません。 | 요청한 파일을 찾을 수 없습니다.
مسیر انتخاب‌شده یک پوشه است، نه فایل. | The selected path is a folder, not a file. | المسار المحدد مجلد وليس ملفاً. | Seçilen yol bir klasör, dosya değil. | Der ausgewählte Pfad ist ein Ordner, keine Datei. | Le chemin sélectionné est un dossier, pas un fichier. | 所选路径是文件夹，而不是文件。 | 選択したパスはファイルではなくフォルダーです。 | 선택한 경로는 파일이 아닌 폴더입니다.
خواندن یا نوشتن فایل با خطا روبه‌رو شد. | A file read or write operation failed. | حدث خطأ أثناء قراءة الملف أو كتابته. | Dosya okuma veya yazma işlemi başarısız oldu. | Beim Lesen oder Schreiben der Datei ist ein Fehler aufgetreten. | Une erreur s’est produite lors de la lecture ou de l’écriture du fichier. | 读取或写入文件时发生错误。 | ファイルの読み取りまたは書き込みに失敗しました。 | 파일을 읽거나 쓰는 중 오류가 발생했습니다.

تاریخ نامعتبر است. نمونه: ۱۴۰۵/۰۲/۱۵ | Invalid date. Example: 1405/02/15 | التاريخ غير صالح. مثال: 1405/02/15 | Geçersiz tarih. Örnek: 1405/02/15 | Ungültiges Datum. Beispiel: 1405/02/15 | Date invalide. Exemple : 1405/02/15 | 日期无效。示例：1405/02/15 | 日付が無効です。例：1405/02/15 | 잘못된 날짜입니다. 예: 1405/02/15
واحد انتخاب‌شده معتبر نیست. | The selected unit is invalid. | الوحدة المحددة غير صالحة. | Seçilen daire geçersiz. | Die ausgewählte Einheit ist ungültig. | Le logement sélectionné est invalide. | 所选单元无效。 | 選択した部屋が無効です。 | 선택한 세대가 올바르지 않습니다.
حساب انتخاب‌شده معتبر نیست. | The selected account is invalid. | الحساب المحدد غير صالح. | Seçilen hesap geçersiz. | Das ausgewählte Konto ist ungültig. | Le compte sélectionné est invalide. | 所选账户无效。 | 選択した口座が無効です。 | 선택한 계정이 올바르지 않습니다.
نوع پرداخت معتبر نیست. | The payment type is invalid. | نوع الدفع غير صالح. | Ödeme türü geçersiz. | Die Zahlungsart ist ungültig. | Le type de paiement est invalide. | 付款类型无效。 | 支払種別が無効です。 | 납부 유형이 올바르지 않습니다.
عنوان هزینه الزامی است. | An expense title is required. | عنوان المصروف مطلوب. | Gider başlığı gereklidir. | Ein Ausgabentitel ist erforderlich. | Le titre de la dépense est obligatoire. | 费用标题为必填项。 | 経費のタイトルは必須です。 | 지출 제목은 필수입니다.
فایل مقصد نمی‌تواند همان پایگاه داده‌ی فعلی باشد. | The destination file cannot be the current database. | لا يمكن أن يكون ملف الوجهة هو قاعدة البيانات الحالية. | Hedef dosya mevcut veritabanıyla aynı olamaz. | Die Zieldatei darf nicht die aktuelle Datenbank sein. | Le fichier de destination ne peut pas être la base de données actuelle. | 目标文件不能是当前数据库文件。 | 保存先ファイルに現在のデータベースを指定できません。 | 대상 파일은 현재 데이터베이스 파일과 같을 수 없습니다.
مبلغ پرداخت باید عددی باشد. | The payment amount must be numeric. | يجب أن يكون مبلغ الدفع رقمياً. | Ödeme tutarı sayısal olmalıdır. | Der Zahlungsbetrag muss numerisch sein. | Le montant du paiement doit être numérique. | 付款金额必须为数字。 | 支払金額は数値である必要があります。 | 납부 금액은 숫자여야 합니다.
مبلغ هزینه باید عددی باشد. | The expense amount must be numeric. | يجب أن يكون مبلغ المصروف رقمياً. | Gider tutarı sayısal olmalıdır. | Der Ausgabenbetrag muss numerisch sein. | Le montant de la dépense doit être numérique. | 费用金额必须为数字。 | 経費金額は数値である必要があります。 | 지출 금액은 숫자여야 합니다.
مبلغ درآمد باید عددی باشد. | The income amount must be numeric. | يجب أن يكون مبلغ الإيراد رقمياً. | Gelir tutarı sayısal olmalıdır. | Der Einnahmenbetrag muss numerisch sein. | Le montant du revenu doit être numérique. | 收入金额必须为数字。 | 収入金額は数値である必要があります。 | 수입 금액은 숫자여야 합니다.
عنوان درآمد الزامی است. | An income title is required. | عنوان الإيراد مطلوب. | Gelir başlığı gereklidir. | Ein Einnahmetitel ist erforderlich. | Le titre du revenu est obligatoire. | 收入标题为必填项。 | 収入のタイトルは必須です。 | 수입 제목은 필수입니다.
نوع شارژ یا پرداختی معتبر نیست. | The charge or contribution type is invalid. | نوع الرسوم أو المساهمة غير صالح. | Aidat veya katkı türü geçersiz. | Die Gebühren- oder Beitragsart ist ungültig. | Le type de charge ou de contribution est invalide. | 费用或缴款类型无效。 | 管理費または拠出金の種類が無効です。 | 관리비 또는 분담금 유형이 올바르지 않습니다.
ساختار فایل پشتیبان معتبر نیست. | The backup file structure is invalid. | بنية ملف النسخة الاحتياطية غير صالحة. | Yedek dosyasının yapısı geçersiz. | Die Struktur der Sicherungsdatei ist ungültig. | La structure du fichier de sauvegarde est invalide. | 备份文件结构无效。 | バックアップファイルの構造が無効です。 | 백업 파일 구조가 올바르지 않습니다.
گفت‌وگوها | Conversations | المحادثات | Sohbetler | Unterhaltungen | Conversations | 对话 | 会話 | 대화
گفت‌وگوی جدید | New chat | محادثة جديدة | Yeni sohbet | Neuer Chat | Nouvelle discussion | 新建对话 | 新しいチャット | 새 채팅
حذف گفت‌وگوی انتخاب‌شده | Delete selected chat | حذف المحادثة المحددة | Seçili sohbeti sil | Ausgewählten Chat löschen | Supprimer la discussion sélectionnée | 删除所选对话 | 選択したチャットを削除 | 선택한 대화 삭제
دستیار مدیریت ساختمان | Building management assistant | مساعد إدارة المبنى | Bina yönetim asistanı | Gebäudeverwaltungsassistent | Assistant de gestion de bâtiment | 楼宇管理助手 | 建物管理アシスタント | 건물 관리 도우미
آماده | Ready | جاهز | Hazır | Bereit | Prêt | 就绪 | 準備完了 | 준비됨
گفت‌وگو بارگذاری شد. | Chat loaded. | تم تحميل المحادثة. | Sohbet yüklendi. | Chat geladen. | Discussion chargée. | 对话已加载。 | チャットを読み込みました。 | 대화를 불러왔습니다.
گفت‌وگوی جدید آماده است. | New chat is ready. | المحادثة الجديدة جاهزة. | Yeni sohbet hazır. | Neuer Chat ist bereit. | La nouvelle discussion est prête. | 新对话已准备就绪。 | 新しいチャットの準備ができました。 | 새 채팅이 준비되었습니다.
حذف گفت‌وگو | Delete chat | حذف المحادثة | Sohbeti sil | Chat löschen | Supprimer la discussion | 删除对话 | チャットを削除 | 대화 삭제
این گفت‌وگو و پیام‌های آن حذف شوند؟ | Delete this chat and its messages? | هل تريد حذف هذه المحادثة ورسائلها؟ | Bu sohbet ve mesajları silinsin mi? | Diesen Chat und seine Nachrichten löschen? | Supprimer cette discussion et ses messages ? | 删除此对话及其消息？ | このチャットとメッセージを削除しますか？ | 이 대화와 메시지를 삭제하시겠습니까?
خطا در دریافت پاسخ | Error receiving response | خطأ في تلقي الرد | Yanıt alınırken hata oluştu | Fehler beim Empfangen der Antwort | Erreur lors de la réception de la réponse | 接收回复时出错 | 応答の受信中にエラーが発生しました | 응답을 받는 중 오류 발생
برای ارسال سریع از Ctrl+Enter استفاده کنید. | Press Ctrl+Enter to send quickly. | اضغط على Ctrl+Enter للإرسال بسرعة. | Hızlı göndermek için Ctrl+Enter tuşlarına basın. | Zum schnellen Senden Ctrl+Enter drücken. | Appuyez sur Ctrl+Entrée pour envoyer rapidement. | 按 Ctrl+Enter 快速发送。 | Ctrl+Enter で素早く送信できます。 | Ctrl+Enter를 눌러 빠르게 보내세요.
برای نمایش دستیار، آن را فعال و تنظیمات را ذخیره کنید. | Enable the assistant and save settings to display it. | فعّل المساعد واحفظ الإعدادات لعرضه. | Asistanı görüntülemek için etkinleştirip ayarları kaydedin. | Aktivieren Sie den Assistenten und speichern Sie die Einstellungen, um ihn anzuzeigen. | Activez l’assistant et enregistrez les paramètres pour l’afficher. | 启用助手并保存设置以显示它。 | アシスタントを表示するには、有効にして設定を保存してください。 | 도우미를 표시하려면 활성화하고 설정을 저장하세요.
در حال آزمایش اتصال... | Testing connection... | جارٍ اختبار الاتصال... | Bağlantı test ediliyor... | Verbindung wird getestet... | Test de la connexion... | 正在测试连接... | 接続をテストしています... | 연결 테스트 중...





# تنظیمات ساختمان و پیام‌های استاندارد رابط کاربری
نام ساختمان | Building name | اسم المبنى | Bina adı | Gebäudename | Nom du bâtiment | 楼宇名称 | 建物名 | 건물 이름
آدرس | Address | العنوان | Adres | Adresse | Adresse | 地址 | 住所 | 주소
نام مدیر | Manager name | اسم المدير | Yönetici adı | Name des Verwalters | Nom du gestionnaire | 管理员姓名 | 管理者名 | 관리자 이름
تلفن مدیر | Manager phone | هاتف المدير | Yönetici telefonu | Telefonnummer des Verwalters | Téléphone du gestionnaire | 管理员电话 | 管理者の電話番号 | 관리자 전화번호
تنظیمات منطقی | General settings | الإعدادات العامة | Genel ayarlar | Allgemeine Einstellungen | Paramètres généraux | 常规设置 | 一般設定 | 일반 설정
تنظیمات PDF و Excel | PDF and Excel settings | إعدادات PDF وExcel | PDF ve Excel ayarları | PDF- und Excel-Einstellungen | Paramètres PDF et Excel | PDF 和 Excel 设置 | PDF・Excel設定 | PDF 및 Excel 설정
اطلاعات ساختمان | Building information | معلومات المبنى | Bina bilgileri | Gebäudeinformationen | Informations sur le bâtiment | 楼宇信息 | 建物情報 | 건물 정보
اندازه قلم (Font Size) | Font size | حجم الخط | Yazı tipi boyutu | Schriftgröße | Taille de police | 字体大小 | フォントサイズ | 글꼴 크기
حالت نمایش (Appearance) | Appearance | المظهر | Görünüm | Darstellung | Apparence | 外观 | 外観 | 모양
زبان رابط کاربری (Language) | Interface language | لغة الواجهة | Arayüz dili | Oberflächensprache | Langue de l’interface | 界面语言 | インターフェース言語 | 인터페이스 언어
نام کارت اول (برنامه) | Account 1 name (in app) | اسم الحساب الأول (في التطبيق) | 1. hesap adı (uygulamada) | Name von Konto 1 (in der App) | Nom du compte 1 (dans l’application) | 账户一名称（应用内） | 口座1の名前（アプリ内） | 계정 1 이름 (앱)
نام کارت اول (در خروجی PDF) | Account 1 name (in PDF export) | اسم الحساب الأول (في ملف PDF) | 1. hesap adı (PDF çıktısında) | Name von Konto 1 (im PDF-Export) | Nom du compte 1 (dans l’export PDF) | 账户一名称（PDF 导出） | 口座1の名前（PDF出力） | 계정 1 이름 (PDF 내보내기)
نام کارت دوم (برنامه) | Account 2 name (in app) | اسم الحساب الثاني (في التطبيق) | 2. hesap adı (uygulamada) | Name von Konto 2 (in der App) | Nom du compte 2 (dans l’application) | 账户二名称（应用内） | 口座2の名前（アプリ内） | 계정 2 이름 (앱)
نام کارت دوم (در خروجی PDF) | Account 2 name (in PDF export) | اسم الحساب الثاني (في ملف PDF) | 2. hesap adı (PDF çıktısında) | Name von Konto 2 (im PDF-Export) | Nom du compte 2 (im PDF-Export) | 账户二名称（PDF 导出） | 口座2の名前（PDF出力） | 계정 2 이름 (PDF 내보내기)
برش | Cut | قص | Kes | Ausschneiden | Couper | 剪切 | 切り取り | 잘라내기
کپی | Copy | نسخ | Kopyala | Kopieren | Copier | 复制 | コピー | 복사
پیست | Paste | لصق | Yapıştır | Einfügen | Coller | 粘贴 | 貼り付け | 붙여넣기
پاک کردن گزارش خطاها ممکن نشد. | Could not clear the error log. | تعذر مسح سجل الأخطاء. | Hata günlüğü temizlenemedi. | Das Fehlerprotokoll konnte nicht gelöscht werden. | Impossible d’effacer le journal des erreurs. | 无法清除错误日志。 | エラーログを消去できませんでした。 | 오류 로그를 지울 수 없습니다.
پشتیبان‌گیری خودکار انجام نشد. لطفاً از اطلاعات نسخه پشتیبان دستی تهیه کنید. | Automatic backup failed. Please create a manual backup. | فشل النسخ الاحتياطي التلقائي. يرجى إنشاء نسخة احتياطية يدوية. | Otomatik yedekleme başarısız oldu. Lütfen elle yedek alın. | Die automatische Sicherung ist fehlgeschlagen. Bitte erstellen Sie eine manuelle Sicherung. | La sauvegarde automatique a échoué. Veuillez créer une sauvegarde manuelle. | 自动备份失败。请手动备份数据。 | 自動バックアップに失敗しました。手動でバックアップしてください。 | 자동 백업에 실패했습니다. 수동으로 백업하세요.

راهنمای استفاده | User guide | دليل الاستخدام | Kullanım kılavuzu | Benutzerhandbuch | Guide d’utilisation | 使用指南 | 使い方ガイド | 사용 설명서
مدل محلی باید API سازگار با OpenAI ارائه کند؛ نمونه Ollama: {}. | A local model must provide an OpenAI-compatible API; Ollama example: {}. | يجب أن يوفر النموذج المحلي واجهة API متوافقة مع OpenAI؛ مثال Ollama: {}. | Yerel model, OpenAI uyumlu bir API sunmalıdır; Ollama örneği: {}. | Ein lokales Modell muss eine OpenAI-kompatible API bereitstellen; Ollama-Beispiel: {}. | Un modèle local doit fournir une API compatible avec OpenAI ; exemple Ollama : {}. | 本地模型必须提供兼容 OpenAI 的 API；Ollama 示例：{}。 | ローカルモデルは OpenAI 互換 API を提供する必要があります。Ollama の例：{}。 | 로컬 모델은 OpenAI 호환 API를 제공해야 합니다. Ollama 예시: {}.
کلید API فقط تا زمان بازبودن برنامه در حافظه نگهداری می‌شود و با بستن برنامه پاک می‌شود. | The API key is kept in memory only while the app is open and is cleared when it closes. | يُحتفظ بمفتاح API في الذاكرة فقط أثناء تشغيل التطبيق، ويُمسح عند إغلاقه. | API anahtarı yalnızca uygulama açıkken bellekte tutulur ve uygulama kapatıldığında silinir. | Der API-Schlüssel wird nur während der Laufzeit im Speicher gehalten und beim Schließen der App gelöscht. | La clé API est conservée en mémoire uniquement pendant l’exécution de l’application et effacée à sa fermeture. | API 密钥仅在应用运行期间保存在内存中，关闭应用时会清除。 | API キーはアプリの起動中のみメモリに保持され、終了時に消去されます。 | API 키는 앱이 실행 중일 때만 메모리에 보관되며 앱을 닫으면 지워집니다.
هنگام استفاده از عامل اجرایی، متن درخواست و اطلاعاتی از پایگاه داده که برای انجام عملیات لازم است، به سرویس هوش مصنوعی انتخاب‌شده ارسال می‌شود؛ از ارسال اطلاعات حساس خودداری کنید و پیش از هر تغییر آن را بررسی کنید. | When using the action agent, the request text and database information needed for an operation are sent to the selected AI service; avoid sending sensitive information and review every proposed change. | عند استخدام الوكيل التنفيذي، يُرسل نص الطلب ومعلومات قاعدة البيانات اللازمة للعملية إلى خدمة الذكاء الاصطناعي المحددة؛ تجنب إرسال المعلومات الحساسة وراجع كل تغيير مقترح. | İşlem aracısı kullanıldığında, istek metni ve işlem için gereken veritabanı bilgileri seçilen yapay zekâ hizmetine gönderilir; hassas bilgi göndermeyin ve önerilen her değişikliği inceleyin. | Bei Verwendung des Aktionsagenten werden der Anfragetext und die für einen Vorgang erforderlichen Datenbankinformationen an den ausgewählten KI-Dienst gesendet. Senden Sie keine sensiblen Daten und prüfen Sie jede vorgeschlagene Änderung. | Lors de l’utilisation de l’agent d’action, le texte de la demande et les données de la base nécessaires à l’opération sont envoyés au service d’IA sélectionné ; évitez les données sensibles et vérifiez chaque modification proposée. | 使用操作代理时，请求文本和执行操作所需的数据库信息会发送到所选 AI 服务；请勿发送敏感信息，并检查每项拟议更改。 | 操作エージェントの使用時、リクエスト文と操作に必要なデータベース情報が選択した AI サービスに送信されます。機密情報の送信を避け、提案された変更を確認してください。 | 작업 에이전트를 사용하면 요청 텍스트와 작업에 필요한 데이터베이스 정보가 선택한 AI 서비스로 전송됩니다. 민감한 정보 전송을 피하고 제안된 변경 사항을 검토하세요.
تاریخچه گفت‌وگوها و داده‌های اصلی برنامه به‌صورت محلی در SQLite ذخیره می‌شوند. | Chat history and the app's primary data are stored locally in SQLite. | يُخزّن سجل المحادثات والبيانات الأساسية للتطبيق محليًا في SQLite. | Sohbet geçmişi ve uygulamanın temel verileri yerel olarak SQLite'ta saklanır. | Chatverlauf und Hauptdaten der App werden lokal in SQLite gespeichert. | L’historique des conversations et les données principales de l’application sont stockés localement dans SQLite. | 聊天记录和应用程序主要数据本地存储在 SQLite 中。 | チャット履歴とアプリの主要データは SQLite にローカル保存されます。 | 대화 기록과 앱의 주요 데이터는 SQLite에 로컬로 저장됩니다.
کلیدهای میانبر | Keyboard shortcuts | اختصارات لوحة المفاتيح | Klavye kısayolları | Tastenkombinationen | Raccourcis clavier | 键盘快捷键 | キーボードショートカット | 키보드 바로 가기
برای هر عملیات فقط یک میانبر فعال است. برای تغییر، ردیف را انتخاب و کلید جدید را فشار دهید. | Each action has one active shortcut. Select a row and press a new key to change it. | لكل إجراء اختصار نشط واحد. اختر صفًا واضغط على مفتاح جديد لتغييره. | Her işlem için tek bir etkin kısayol vardır. Değiştirmek için bir satır seçip yeni tuşa basın. | Für jede Aktion gibt es genau ein aktives Tastenkürzel. Wählen Sie eine Zeile und drücken Sie eine neue Taste. | Chaque action possède un seul raccourci actif. Sélectionnez une ligne et appuyez sur une nouvelle touche. | 每项操作只能有一个快捷键。选择一行并按下新按键即可更改。 | 各操作に設定できるショートカットは1つです。行を選択して新しいキーを押してください。 | 각 작업에는 하나의 바로 가기만 사용할 수 있습니다. 행을 선택하고 새 키를 누르세요.
عملکرد | Action | الإجراء | İşlem | Aktion | Action | 操作 | 操作 | 작업
میانبر فعلی | Current shortcut | الاختصار الحالي | Geçerli kısayol | Aktuelles Tastenkürzel | Raccourci actuel | 当前快捷键 | 現在のショートカット | 현재 바로 가기
ابتدا یک میانبر را انتخاب کنید. | Select a shortcut first. | اختر اختصارًا أولاً. | Önce bir kısayol seçin. | Wählen Sie zuerst ein Tastenkürzel aus. | Sélectionnez d’abord un raccourci. | 请先选择一个快捷键。 | まずショートカットを選択してください。 | 먼저 바로 가기를 선택하세요.
تغییر میانبر | Change shortcut | تغيير الاختصار | Kısayolu değiştir | Tastenkürzel ändern | Modifier le raccourci | 更改快捷键 | ショートカットを変更 | 바로 가기 변경
کلید یا ترکیب کلیدهای موردنظر را فشار دهید؛ برای لغو پنجره را ببندید. | Press the desired key or key combination. Close this window to cancel. | اضغط على المفتاح أو مجموعة المفاتيح المطلوبة. أغلق هذه النافذة للإلغاء. | İstediğiniz tuşa veya tuş birleşimine basın. İptal etmek için bu pencereyi kapatın. | Drücken Sie die gewünschte Taste oder Tastenkombination. Schließen Sie dieses Fenster zum Abbrechen. | Appuyez sur la touche ou la combinaison souhaitée. Fermez cette fenêtre pour annuler. | 按下所需的按键或组合键。关闭此窗口以取消。 | 希望するキーまたはキーの組み合わせを押してください。キャンセルするにはこのウィンドウを閉じます。 | 원하는 키 또는 키 조합을 누르세요. 취소하려면 이 창을 닫으세요.
تداخل میانبر | Shortcut conflict | تعارض الاختصار | Kısayol çakışması | Tastenkürzelkonflikt | Conflit de raccourci | 快捷键冲突 | ショートカットの競合 | 바로 가기 충돌
این کلید قبلاً برای «{}» استفاده شده است. | This key is already assigned to “{}”. | هذا المفتاح مخصص بالفعل لـ «{}». | Bu tuş zaten “{}” için atanmış. | Diese Taste ist bereits „{}“ zugewiesen. | Cette touche est déjà attribuée à « {} ». | 此按键已分配给“{}”。 | このキーは既に「{}」に割り当てられています。 | 이 키는 이미 '{}'에 할당되어 있습니다.
بازنشانی | Reset | إعادة ضبط | Sıfırla | Zurücksetzen | Réinitialiser | 重置 | リセット | 초기화
همه میانبرها به حالت پیش‌فرض برگردند؟ | Restore all shortcuts to their defaults? | هل تريد استعادة جميع الاختصارات إلى الإعدادات الافتراضية؟ | Tüm kısayollar varsayılan ayarlarına döndürülsün mü? | Alle Tastenkürzel auf die Standardwerte zurücksetzen? | Restaurer tous les raccourcis par défaut ? | 是否将所有快捷键恢复为默认值？ | すべてのショートカットを既定値に戻しますか？ | 모든 바로 가기를 기본값으로 복원할까요?
غیرفعال کردن | Disable | تعطيل | Devre dışı bırak | Deaktivieren | Désactiver | 禁用 | 無効にする | 사용 안 함
بازنشانی پیش‌فرض‌ها | Reset defaults | إعادة الإعدادات الافتراضية | Varsayılanları sıfırla | Standards wiederherstellen | Rétablir les valeurs par défaut | 恢复默认设置 | 既定値に戻す | 기본값으로 재설정
ذخیره میانبرها | Save shortcuts | حفظ الاختصارات | Kısayolları kaydet | Tastenkürzel speichern | Enregistrer les raccourcis | 保存快捷键 | ショートカットを保存 | 바로 가기 저장
تنظیمات کلیدهای میانبر ذخیره شد. | Keyboard shortcut settings saved. | تم حفظ إعدادات اختصارات لوحة المفاتيح. | Klavye kısayolu ayarları kaydedildi. | Tastenkürzeleinstellungen gespeichert. | Paramètres des raccourcis clavier enregistrés. | 键盘快捷键设置已保存。 | キーボードショートカットの設定を保存しました。 | 키보드 바로 가기 설정이 저장되었습니다.
رفتن به داشبورد | Go to dashboard | الانتقال إلى لوحة المعلومات | Kontrol paneline git | Zum Dashboard wechseln | Aller au tableau de bord | 转到仪表板 | ダッシュボードへ移動 | 대시보드로 이동
رفتن به ثبت ماهانه | Go to monthly records | الانتقال إلى السجل الشهري | Aylık kayıtlara git | Zu den Monatsdaten wechseln | Aller aux données mensuelles | 转到月度记录 | 月次記録へ移動 | 월별 기록으로 이동
رفتن به واحدها | Go to units | الانتقال إلى الوحدات | Dairelere git | Zu den Einheiten wechseln | Aller aux logements | 转到单元 | ユニットへ移動 | 세대로 이동
رفتن به بدهکاران | Go to debtors | الانتقال إلى المدينين | Borçlulara git | Zu den Schuldnern wechseln | Aller aux débiteurs | 转到欠款人 | 未払い一覧へ移動 | 미납자 목록으로 이동
رفتن به تنظیمات | Go to settings | الانتقال إلى الإعدادات | Ayarlara git | Zu den Einstellungen wechseln | Aller aux paramètres | 转到设置 | 設定へ移動 | 설정으로 이동
تازه‌سازی صفحه | Refresh page | تحديث الصفحة | Sayfayı yenile | Seite aktualisieren | Actualiser la page | 刷新页面 | ページを更新 | 페이지 새로고침
رفتن به کادر جست‌وجو | Focus search field | الانتقال إلى حقل البحث | Arama alanına odaklan | Suchfeld fokussieren | Activer le champ de recherche | 聚焦搜索框 | 検索欄にフォーカス | 검색 입력란으로 이동
افزودن مورد جدید | Add new item | إضافة عنصر جديد | Yeni öğe ekle | Neuen Eintrag hinzufügen | Ajouter un nouvel élément | 添加新项目 | 新しい項目を追加 | 새 항목 추가
ذخیره تنظیمات | Save settings | حفظ الإعدادات | Ayarları kaydet | Einstellungen speichern | Enregistrer les paramètres | 保存设置 | 設定を保存 | 설정 저장
تهیه گزارش PDF | Create PDF report | إنشاء تقرير PDF | PDF raporu oluştur | PDF-Bericht erstellen | Créer un rapport PDF | 生成 PDF 报告 | PDF レポートを作成 | PDF 보고서 만들기
ویرایش مورد انتخاب‌شده | Edit selected item | تعديل العنصر المحدد | Seçili öğeyi düzenle | Ausgewählten Eintrag bearbeiten | Modifier l’élément sélectionné | 编辑所选项目 | 選択した項目を編集 | 선택한 항목 편집
حذف مورد انتخاب‌شده | Delete selected item | حذف العنصر المحدد | Seçili öğeyi sil | Ausgewählten Eintrag löschen | Supprimer l’élément sélectionné | 删除所选项目 | 選択した項目を削除 | 선택한 항목 삭제
باز کردن مورد انتخاب‌شده | Open selected item | فتح العنصر المحدد | Seçili öğeyi aç | Ausgewählten Eintrag öffnen | Ouvrir l’élément sélectionné | 打开所选项目 | 選択した項目を開く | 선택한 항목 열기
رفتن به ماه قبل | Go to previous month | الانتقال إلى الشهر السابق | Önceki aya git | Zum Vormonat wechseln | Aller au mois précédent | 转到上个月 | 前月へ移動 | 이전 달로 이동
رفتن به ماه بعد | Go to next month | الانتقال إلى الشهر التالي | Sonraki aya git | Zum nächsten Monat wechseln | Aller au mois suivant | 转到下个月 | 翌月へ移動 | 다음 달로 이동
بستن پنجره فرعی | Close secondary window | إغلاق النافذة الفرعية | İkincil pencereyi kapat | Sekundäres Fenster schließen | Fermer la fenêtre secondaire | 关闭辅助窗口 | サブウィンドウを閉じる | 보조 창 닫기
ناوبری | Navigation | التنقل | Gezinme | Navigation | Navigation | 导航 | ナビゲーション | 탐색
عمومی | General | عام | Genel | Allgemein | Général | 常规 | 一般 | 일반
عملیات | Actions | الإجراءات | İşlemler | Aktionen | Opérations | 操作 | 操作 | 작업
گزارش‌ها | Reports | التقارير | Raporlar | Berichte | Rapports | 报告 | レポート | 보고서
کلیپ‌بورد | Clipboard | الحافظة | Pano | Zwischenablage | Presse-papiers | 剪贴板 | クリップボード | 클립보드
میانبر نامعتبر | Invalid shortcut | اختصار غير صالح | Geçersiz kısayol | Ungültiges Tastenkürzel | Raccourci non valide | 快捷键无效 | 無効なショートカット | 잘못된 바로 가기
برای جلوگیری از اختلال در تایپ، از ترکیب Ctrl یا Alt یا یک کلید عملکردی استفاده کنید. | To avoid interfering with typing, use Ctrl or Alt with a key, or a function key. | لتجنب التأثير على الكتابة، استخدم Ctrl أو Alt مع مفتاح أو مفتاح وظيفة. | Yazmayı engellememek için Ctrl veya Alt içeren bir birleşim ya da işlev tuşu kullanın. | Um die Eingabe nicht zu stören, verwenden Sie Ctrl oder Alt mit einer Taste oder eine Funktionstaste. | Pour ne pas gêner la saisie, utilisez Ctrl ou Alt avec une touche, ou une touche de fonction. | 为避免影响正常输入，请使用包含 Ctrl 或 Alt 的组合键，或功能键。 | 入力を妨げないよう、Ctrl または Alt を含む組み合わせ、またはファンクションキーを使用してください。 | 입력을 방해하지 않도록 Ctrl 또는 Alt 조합이나 기능 키를 사용하세요.
"""

class I18n:
    def __init__(self):
        self.lang = "fa"
        self._tables = {}

    def set_language(self, lang):
        # توجه: هماهنگی فونت UI مسئولیت App است (متد App._apply_ui_font)؛ I18n فقط زبان را نگه می‌دارد.
        # آزمون دستی: تغییر زبان باید فقط self.lang را عوض کند و App ظاهر را جداگانه هماهنگ کند.
        self.lang = lang if lang == "fa" or lang in _LANG_ORDER else "fa"

    @property
    def rtl(self):
        return self.lang in RTL_LANGS

    def _build_table(self):
        """جدول ترجمه‌ی زبان غیرفارسی را می‌سازد؛ کش در _table مدیریت می‌شود."""
        column = _LANG_ORDER.index(self.lang) + 1
        table = {}
        for number, line in enumerate(_RAW.strip().splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip().replace("\\n", "\n") for p in line.split(" | ")]
            if len(parts) != 9:
                AppLogger.warning(
                    f"I18n row {number} ignored: expected 9 columns, got {len(parts)}"
                )
                continue
            normalized_key = _norm_key(parts[0])
            if normalized_key in table:
                AppLogger.warning(
                    f"I18n row {number} ignored: duplicate key {parts[0]!r}"
                )
                continue
            table[normalized_key] = parts[column]
        return table

    def _table(self):
        # حتی جدول خالی فارسی هم یک بار ساخته و در کش نگهداری می‌شود.
        # آزمون دستی: دو بار _table() را برای fa و en فراخوانی کنید؛ شیء جدول هر زبان باید یکسان بماند.
        if self.lang not in self._tables:
            self._tables[self.lang] = {} if self.lang == "fa" else self._build_table()
        return self._tables[self.lang]

    def t(self, key, *args):
        # برای فارسی و سایر زبان‌ها فقط از جدول ترجمه استفاده می‌شود.
        text = self._table().get(_norm_key(key), key)
        if args:
            try:
                text = text.format(*args)
            except Exception as exc:
                AppLogger.warning(f"I18n format fallback for {key!r}: {exc}")
                # در خطای قالب‌بندی نیز همان مقدار جدول ترجمه یا کلید اصلی برگردانده می‌شود.
                text = self._table().get(_norm_key(key), key)
                try:
                    text = text.format(*args)
                except Exception as fallback_exc:
                    AppLogger.warning(f"I18n Persian fallback format failed: {fallback_exc}")
                    # مسیر جایگزین نهایی نیز بدون جایگزینی واژه‌ای عمل می‌کند.
                    text = self._table().get(_norm_key(key), key)
                    text = text.replace("{", "").replace("}", "")
        return text


i18n = I18n()
T = i18n.t

def _install_messagebox_translation():
    """Translate message-box titles and bodies at the final display boundary."""
    names = ("showinfo", "showwarning", "showerror", "askquestion",
             "askokcancel", "askyesno", "askyesnocancel", "askretrycancel")
    for name in names:
        original = getattr(messagebox, name, None)
        if original is None or getattr(original, "_building_manager_i18n", False):
            continue

        def make_wrapper(function):
            def translated(*args, **kwargs):
                values = list(args)
                if values:
                    if values[0] is not None:
                        values[0] = T(str(values[0]))
                elif kwargs.get("title") is not None:
                    kwargs["title"] = T(str(kwargs["title"]))
                if len(values) > 1:
                    if values[1] is not None:
                        values[1] = T(str(values[1]))
                elif kwargs.get("message") is not None:
                    kwargs["message"] = T(str(kwargs["message"]))
                return function(*values, **kwargs)
            translated._building_manager_i18n = True
            return translated

        setattr(messagebox, name, make_wrapper(original))


_install_messagebox_translation()



def _validate_raw_i18n():
    """Validate all raw translation rows and raise when malformed or duplicated."""
    seen = set()
    failures = []
    for number, line in enumerate(_RAW.strip().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split(" | ")]
        if len(parts) != 9:
            failures.append(f"row {number}: expected 9 columns, got {len(parts)}")
            continue
        key = _norm_key(parts[0])
        if not key:
            failures.append(f"row {number}: empty key")
        elif any(not part for part in parts[1:]):
            failures.append(f"row {number}: empty translation column")
        elif key in seen:
            failures.append(f"row {number}: duplicate key {parts[0]!r}")
        else:
            seen.add(key)
    if failures:
        details = "; ".join(failures)
        AppLogger.warning(f"_validate_raw_i18n failed: {details}")
        raise AssertionError(f"_validate_raw_i18n failed: {details}")


def month_name(month):
    return T(MONTHS[month - 1])


# ----------------------------------------------------------------------
#  لایه‌ی داده (SQLite)
# ----------------------------------------------------------------------
# دو حساب مستقل‌اند؛ هرکدام مبلغ و ریزمبالغ واحدی خود را دارند،
# اما الگوریتم محاسبه و انتقال بدهی/بستانکاری برای هر دو یکسان است.
ASSESS = {KIND_CHARGE: ("charge_per_unit", "unit_charges"),
          KIND_CONTRIB: ("payment_per_unit", "unit_payments")}
ZERO_FLOW = (0, 0, 0, 0, 0, 0)   # شارژ، پرداختی، هزینه‌های دو حساب، درآمدهای دو حساب


# نبودن default با None تفاوت دارد؛ None صریح باید به‌عنوان مقدار پیش‌فرض حفظ شود.
_UNSET = object()



__all__ = [name for name in globals() if not name.startswith('__')]
