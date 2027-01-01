.class public final LX96Day527;
.super Ljava/lang/Object;


# X96_527: a room by day is no longer taken for outdoors at dusk. X96_515 tells dusk by the colour of the light and the distance in focus. On 31 Dec, 10:44 and 10:49, his living room (in focus at 12 m, red / blue 1.31) and his kitchen (10 m, 1.38)
# were as far and as cool: planned 30 of 255 brighter and without our EV offset for rooms, while a gnome, a snowman and a painting in the same rooms were rooms: more than a stop apart. Asked with a picture, he took the darker one five times.
# Two things the phone knows decide now: how high the sun stands (clock and time zone; no location is asked for), and how much light that gives outside even under dark clouds. A place that is much darker than that is a room, whatever its colour.
# His 39 photos by day of 30 and 31 Dec: the two rooms change, one photo moves by 1 of 255, nothing else. With the sun near the horizon or down nothing is asked, so dusk, evenings and lamps stay as they are.
#   sun      the usual short formula (Astronomical Almanac), to 0.02 degrees; the place is that of the time zone, so in a large zone it can be 5 degrees off: everything is reckoned with the sun 2 degrees lower
#   clear    light of a clear sky by the height of the sun (Seidelmann 1992); a tenth of it under dark clouds. 5.2e11 / (ns x ISO, as the 35 mm sees it) is about the lux of a scene
#   out      under 0.05 of that a room, from 0.09 on it can be outside. Rooms by day in 127 looked at scenes 0.003 to 0.13 (living room and kitchen 0.02), outside 0.10 and more
# Then, as far as X96_515 would have said "outdoors": planned 16 of 255 brighter (20 is daylight) and our EV offset for rooms. Living room -0.75, kitchen -1.0 stop against 526, both within 0.05 of the picture he took.
# With the sun over 9 degrees nothing is dusk any more: 20 as by day instead of 30 for a dim place that could be outside (30 again from 4 degrees down).
# Off, as in 526: x96_day527_off.txt


# static fields
.field private static volatile at:J

.field private static volatile broken:Z

.field private static volatile high:D


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# log10 of the lux a clear sky gives on the ground, h: height of the sun in degrees
.method static clear(D)D
    .locals 9

    const/16 v0, 0x10

    new-array v0, v0, [D

    fill-array-data v0, :array_0

    const/4 v1, 0x0

    :goto_0
    add-int/lit8 v2, v1, 0x2

    aget-wide v3, v0, v2

    cmpg-double v5, p0, v3

    if-ltz v5, :cond_0

    const/16 v5, 0xc

    if-ge v1, v5, :cond_0

    move v1, v2

    goto :goto_0

    :cond_0
    aget-wide v5, v0, v1

    sub-double/2addr p0, v5

    sub-double/2addr v3, v5

    div-double/2addr p0, v3

    add-int/lit8 v2, v1, 0x1

    aget-wide v5, v0, v2

    add-int/lit8 v2, v1, 0x3

    aget-wide v7, v0, v2

    sub-double/2addr v7, v5

    mul-double/2addr p0, v7

    add-double/2addr p0, v5

    return-wide p0

    :array_0
    .array-data 8
        -0x4000000000000000L
        0x40023d70a3d70a3dL
        0x0
        0x40070a3d70a3d70aL
        0x4000000000000000L
        0x400a3d70a3d70a3dL
        0x4014000000000000L
        0x400d333333333333L
        0x4024000000000000L
        0x4010333333333333L
        0x4034000000000000L
        0x4011c28f5c28f5c3L
        0x4044000000000000L
        0x401351eb851eb852L
        0x4056800000000000L
        0x401470a3d70a3d71L
    .end array-data
.end method

# how high the sun stands now, in degrees; -99: not known (time zone without a place, switched off)
.method static height()D
    .locals 8

    const-wide v6, -0x3fa7400000000000L

    sget-boolean v0, LX96Day527;->broken:Z

    if-nez v0, :cond_2

    const-string v0, "x96_day527_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_2

    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v0

    sget-wide v2, LX96Day527;->at:J

    sub-long v2, v0, v2

    const-wide/16 v4, 0x0

    cmp-long v4, v2, v4

    if-ltz v4, :cond_0

    const-wide/16 v4, 0x7530

    cmp-long v4, v2, v4

    if-gez v4, :cond_0

    sget-wide v0, LX96Day527;->high:D

    return-wide v0

    :cond_0
    invoke-static {}, Ljava/util/TimeZone;->getDefault()Ljava/util/TimeZone;

    move-result-object v2

    invoke-virtual {v2}, Ljava/util/TimeZone;->getID()Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, LX96Day527;->place(Ljava/lang/String;)[D

    move-result-object v2

    if-eqz v2, :cond_1

    const/4 v3, 0x0

    aget-wide v4, v2, v3

    const/4 v3, 0x1

    aget-wide v6, v2, v3

    move-wide v2, v0

    invoke-static/range {v2 .. v7}, LX96Day527;->sun(JDD)D

    move-result-wide v6

    :cond_1
    sput-wide v6, LX96Day527;->high:D

    sput-wide v0, LX96Day527;->at:J

    :cond_2
    return-wide v6
.end method

# what X96_515 adds to the 20 of daylight, v (10, or 15) times r (0 daylight, 1 as dark as dusk): v only as far as the sun is low, and 4 less where it is a room. out: from below
.method static more(FFF)F
    .locals 6

    mul-float v0, p0, p1

    invoke-static {}, LX96Day527;->height()D

    move-result-wide v1

    const-wide/16 v3, 0x0

    cmpl-double v5, v1, v3

    if-ltz v5, :cond_0

    const-wide/high16 v3, 0x4022000000000000L

    sub-double v1, v3, v1

    const-wide/high16 v3, 0x4014000000000000L

    div-double/2addr v1, v3

    invoke-static {v1, v2}, LX96Day527;->part(D)D

    move-result-wide v1

    double-to-float v1, v1

    mul-float/2addr v0, v1

    mul-float/2addr v0, p2

    const/high16 v1, 0x3f800000

    sub-float/2addr v1, p2

    mul-float/2addr v1, p1

    const/high16 v2, 0x40800000

    mul-float/2addr v1, v2

    sub-float/2addr v0, v1

    :cond_0
    return v0
.end method

# X96Corner502.plan asks: can this place be outside at this hour? 1 yes (or not known), 0 no, too dark, a room. sure, r: how far X96_515 takes it for outside, and for as dark as dusk
.method static out(Ljava/lang/String;JFF)F
    .locals 8

    const/high16 v0, 0x3f800000

    const/4 v1, 0x0

    cmpl-float v2, p3, v1

    if-lez v2, :cond_2

    cmpl-float v2, p4, v1

    if-lez v2, :cond_2

    :try_start_0
    invoke-static {}, LX96Day527;->height()D

    move-result-wide v2

    const-wide/16 v4, 0x0

    cmpl-double v1, v2, v4

    if-ltz v1, :cond_2

    long-to-double v4, p1

    const-string v1, "3"

    invoke-virtual {v1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_1

    const-string v1, "4"

    invoke-virtual {v1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    const-wide v6, 0x4003333333333333L

    div-double/2addr v4, v6

    goto :cond_1

    :cond_0
    const-wide v6, 0x3ff999999999999aL

    div-double/2addr v4, v6

    :cond_1
    const-wide/high16 v6, 0x4000000000000000L

    sub-double/2addr v2, v6

    invoke-static {v2, v3}, LX96Day527;->clear(D)D

    move-result-wide v2

    const-wide/high16 v6, 0x4024000000000000L

    invoke-static {v6, v7, v2, v3}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v2

    mul-double/2addr v2, v4

    const-wide v4, 0x4292eae09c800000L

    div-double/2addr v4, v2

    const-wide v2, 0x3fa999999999999aL

    sub-double/2addr v4, v2

    const-wide v2, 0x3fa47ae147ae147bL

    div-double/2addr v4, v2

    invoke-static {v4, v5}, LX96Day527;->part(D)D

    move-result-wide v2

    double-to-float v0, v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_2
    :goto_0
    return v0

    :catchall_0
    move-exception v1

    const/4 v0, 0x1

    sput-boolean v0, LX96Day527;->broken:Z

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    const-string v0, "X96_527 rooms by day as in 526: "

    invoke-virtual {v0, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/high16 v0, 0x3f800000

    goto :goto_0
.end method

.method private static part(D)D
    .locals 2

    const-wide/high16 v0, 0x3ff0000000000000L

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/16 v0, 0x0

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->max(DD)D

    move-result-wide p0

    return-wide p0
.end method

# the place a time zone stands for, latitude and longitude in whole degrees (zone.tab and the old names of the tz database, public domain; test/zones527.py); null: not in the list
.method static place(Ljava/lang/String;)[D
    .locals 7

    const-string v0, ";Africa/Abidjan 5 -4;Africa/Accra 6 0;Africa/Addis_Ababa 9 39;Africa/Algiers 37 3;Africa/Asmara 15 39;Africa/Asmera 15 39;Africa/Bamako 13 -8;Africa/Bangui 4 19;Africa/Banjul 13 -17;Africa/Bissau 12 -16;Africa/Blantyre -16 35;Africa/Brazzaville -4 15;Africa/Bujumbura -3 29;Africa/Cairo 30 31;Africa/Casablanca 34 -8;Africa/Ceuta 36 -5;Africa/Conakry 10 -14;Africa/Dakar 15 -17;Africa/Dar_es_Salaam -7 39;Africa/Djibouti 12 43;Africa/Douala 4 10;Africa/El_Aaiun 27 -13;Africa/Freetown 8 -13;Africa/Gaborone -25 26;Africa/Harare -18 31;Africa/Johannesburg -26 28;Africa/Juba 5 32;Africa/Kampala 0 32;Africa/Khartoum 16 33;Africa/Kigali -2 30;Africa/Kinshasa -4 15;Africa/Lagos 6 3;Africa/Libreville 0 9;Africa/Lome 6 1;Africa/Luanda -9 13;Africa/Lubumbashi -12 27;Africa/Lusaka -15 28;Africa/Malabo 4 9;Africa/Maputo -26 33;Africa/Maseru -29 28;Africa/Mbabane -26 31;Africa/Mogadishu 2 45;Africa/Monrovia 6 -11;Africa/Nairobi -1 37;Africa/Ndjamena 12 15;Africa/Niamey 14 2;Africa/Nouakchott 18 -16;Africa/Ouagadougou 12 -2;Africa/Porto-Novo 6 3;Africa/Sao_Tome 0 7;Africa/Timbuktu 13 -8;Africa/Tripoli 33 13;Africa/Tunis 37 10;Africa/Windhoek -23 17;America/Adak 52 -177;America/Anchorage 61 -150;America/Anguilla 18 -63;America/Antigua 17 -62;America/Araguaina -7 -48;America/Argentina/Buenos_Aires -35 -58;America/Argentina/Catamarca -28 -66;America/Argentina/ComodRivadavia -28 -66;America/Argentina/Cordoba -31 -64;America/Argentina/Jujuy -24 -65;America/Argentina/La_Rioja -29 -67;America/Argentina/Mendoza -33 -69;America/Argentina/Rio_Gallegos -52 -69;America/Argentina/Salta -25 -65;America/Argentina/San_Juan -32 -69;America/Argentina/San_Luis -33 -66;America/Argentina/Tucuman -27 -65;America/Argentina/Ushuaia -55 -68;America/Aruba 12 -70;America/Asuncion -25 -58;America/Atikokan 49 -92;America/Atka 52 -177;America/Bahia -13 -39;America/Bahia_Banderas 21 -105;America/Barbados 13 -60;America/Belem -1 -48;America/Belize 18 -88;America/Blanc-Sablon 51 -57;America/Boa_Vista 3 -61;America/Bogota 5 -74;America/Boise 44 -116;America/Buenos_Aires -35 -58;America/Cambridge_Bay 69 -105;America/Campo_Grande -20 -55;America/Cancun 21 -87;America/Caracas 10 -67;America/Catamarca -28 -66;America/Cayenne 5 -52;America/Cayman 19 -81;America/Chicago 42 -88;America/Chihuahua 29 -106;America/Ciudad_Juarez 32 -106;America/Coral_Harbour 49 -92;America/Cordoba -31 -64;America/Costa_Rica 10 -84;America/Coyhaique -46 -72;America/Creston 49 -117;America/Cuiaba -16 -56;America/Curacao 12 -69;America/Danmarkshavn 77 -19;America/Dawson 64 -139;America/Dawson_Creek 56 -120;America/Denver 40 -105;America/Detroit 42 -83;America/Dominica 15 -61;America/Edmonton 54 -113;America/Eirunepe -7 -70;America/El_Salvador 14 -89;America/Ensenada 33 -117;America/Fort_Nelson 59 -123;America/Fort_Wayne 40 -86;America/Fortaleza -4 -38;America/Glace_Bay 46 -60;America/Godthab 64 -52;America/Goose_Bay 53 -60;America/Grand_Turk 21 -71;America/Grenada 12 -62;America/Guadeloupe 16 -62;America/Guatemala 15 -91;America/Guayaquil -2 -80;America/Guyana 7 -58;America/Halifax 45 -64;America/Havana 23 -82;America/Hermosillo 29 -111;America/Indiana/Indianapolis 40 -86;America/Indiana/Knox 41 -87;America/Indiana/Marengo 38 -86;America/Indiana/Petersburg 38 -87;America/Indiana/Tell_City 38 -87;America/Indiana/Vevay 39 -85;America/Indiana/Vincennes 39 -88;America/Indiana/Winamac 41 -87;America/Indianapolis 40 -86;America/Inuvik 68 -134;America/Iqaluit 64 -68;America/Jamaica 18 -77;America/Jujuy -24 -65;America/Juneau 58 -134;America/Kentucky/Louisville 38 -86;America/Kentucky/Monticello 37 -85;America/Knox_IN 41 -87;America/Kralendijk 12 -68;America/La_Paz -16 -68;America/Lima -12 -77;America/Los_Angeles 34 -118;America/Louisville 38 -86;America/Lower_Princes 18 -63;America/Maceio -10 -36;America/Managua 12 -86;America/Manaus -3 -60;America/Marigot 18 -63;America/Martinique 15 -61;America/Matamoros 26 -98;America/Mazatlan 23 -106;America/Mendoza -33 -69;America/Menominee 45 -88;America/Merida 21 -90;America/Metlakatla 55 -132;America/Mexico_City 19 -99;America/Miquelon 47 -56;America/Moncton 46 -65;America/Monterrey 26 -100;America/Montevideo -35 -56;America/Montreal 44 -79;America/Montserrat 17 -62;America/Nassau 25 -77;America/New_York 41 -74;America/Nipigon 44 -79;America/Nome 65 -165;America/Noronha -4 -32;America/North_Dakota/Beulah 47 -102;America/North_Dakota/Center 47 -101;America/North_Dakota/New_Salem 47 -101;America/Nuuk 64 -52;America/Ojinaga 30 -104;America/Panama 9 -80;America/Pangnirtung 64 -68;America/Paramaribo 6 -55;America/Phoenix 33 -112;America/Port-au-Prince 19 -72;America/Port_of_Spain 11 -62;America/Porto_Acre -10 -68;America/Porto_Velho -9 -64;America/Puerto_Rico 18 -66;America/Punta_Arenas -53 -71;America/Rainy_River 50 -97;America/Rankin_Inlet 63 -92;America/Recife -8 -35;America/Regina 50 -105;America/Resolute 75 -95;America/Rio_Branco -10 -68;America/Rosario -31 -64;America/Santa_Isabel 33 -117;America/Santarem -2 -55;America/Santiago -33 -71;America/Santo_Domingo 18 -70;America/Sao_Paulo -24 -47;America/Scoresbysund 70 -22;America/Shiprock 40 -105;America/Sitka 57 -135;America/St_Barthelemy 18 -63;America/St_Johns 48 -53;America/St_Kitts 17 -63;America/St_Lucia 14 -61;America/St_Thomas 18 -65;America/St_Vincent 13 -61;America/Swift_Current 50 -108;America/Tegucigalpa 14 -87;America/Thule 77 -69;America/Thunder_Bay 44 -79;America/Tijuana 33 -117;America/Toronto 44 -79;America/Tortola 18 -65;America/Vancouver 49 -123;America/Virgin 18 -65;America/Whitehorse 61 -135;America/Winnipeg 50 -97;America/Yakutat 60 -140;America/Yellowknife 54 -113;Antarctica/Casey -66 111;Antarctica/Davis -69 78;Antarctica/DumontDUrville -67 140;Antarctica/Macquarie -54 159;Antarctica/Mawson -68 63;Antarctica/McMurdo -78 167;Antarctica/Palmer -65 -64;Antarctica/Rothera -68 -68;Antarctica/South_Pole -78 167;Antarctica/Syowa -69 40;Antarctica/Troll -72 3;Antarctica/Vostok -78 107;Arctic/Longyearbyen 78 16;Asia/Aden 13 45;Asia/Almaty 43 77;Asia/Amman 32 36;Asia/Anadyr 65 177;Asia/Aqtau 45 50;Asia/Aqtobe 50 57;Asia/Ashgabat 38 58;Asia/Ashkhabad 38 58;Asia/Atyrau 47 52;Asia/Baghdad 33 44;Asia/Bahrain 26 51;Asia/Baku 40 50;Asia/Bangkok 14 101;Asia/Barnaul 53 84;Asia/Beirut 34 36;Asia/Bishkek 43 75;Asia/Brunei 5 115;Asia/Calcutta 23 88;Asia/Chita 52 113;Asia/Choibalsan 48 107;Asia/Chongqing 31 121;Asia/Chungking 31 121;Asia/Colombo 7 80;Asia/Dacca 24 90;Asia/Damascus 34 36;Asia/Dhaka 24 90;Asia/Dili -9 126;Asia/Dubai 25 55;Asia/Dushanbe 39 69;Asia/Famagusta 35 34;Asia/Gaza 32 34;Asia/Harbin 31 121;Asia/Hebron 32 35;Asia/Ho_Chi_Minh 11 107;Asia/Hong_Kong 22 114;Asia/Hovd 48 92;Asia/Irkutsk 52 104;Asia/Istanbul 41 29;Asia/Jakarta -6 107;Asia/Jayapura -3 141;Asia/Jerusalem 32 35;Asia/Kabul 35 69;Asia/Kamchatka 53 159;Asia/Karachi 25 67;Asia/Kashgar 44 88;Asia/Kathmandu 28 85;Asia/Katmandu 28 85;Asia/Khandyga 63 136;Asia/Kolkata 23 88;Asia/Krasnoyarsk 56 93;Asia/Kuala_Lumpur 3 102;Asia/Kuching 2 110;Asia/Kuwait 29 48;Asia/Macao 22 114;Asia/Macau 22 114;Asia/Magadan 60 151;Asia/Makassar -5 119;Asia/Manila 15 121;Asia/Muscat 24 59;Asia/Nicosia 35 33;Asia/Novokuznetsk 54 87;Asia/Novosibirsk 55 83;Asia/Omsk 55 73;Asia/Oral 51 51;Asia/Phnom_Penh 12 105;Asia/Pontianak 0 109;Asia/Pyongyang 39 126;Asia/Qatar 25 52;Asia/Qostanay 53 64;Asia/Qyzylorda 45 65;Asia/Rangoon 17 96;Asia/Riyadh 25 47;Asia/Saigon 11 107;Asia/Sakhalin 47 143;Asia/Samarkand 40 67;Asia/Seoul 38 127;Asia/Shanghai 31 121;Asia/Singapore 1 104;Asia/Srednekolymsk 67 154;Asia/Taipei 25 122;Asia/Tashkent 41 69;Asia/Tbilisi 42 45;Asia/Tehran 36 51;Asia/Tel_Aviv 32 35;Asia/Thimbu 27 90;Asia/Thimphu 27 90;Asia/Tokyo 36 140;Asia/Tomsk 56 85;Asia/Ujung_Pandang -5 119;Asia/Ulaanbaatar 48 107;Asia/Ulan_Bator 48 107;Asia/Urumqi 44 88;Asia/Ust-Nera 65 143;Asia/Vientiane 18 103;Asia/Vladivostok 43 132;Asia/Yakutsk 62 130;Asia/Yangon 17 96;Asia/Yekaterinburg 57 61;Asia/Yerevan 40 44;Atlantic/Azores 38 -26;Atlantic/Bermuda 32 -65;Atlantic/Canary 28 -15;Atlantic/Cape_Verde 15 -24;Atlantic/Faeroe 62 -7;Atlantic/Faroe 62 -7;Atlantic/Jan_Mayen 60 11;Atlantic/Madeira 33 -17;Atlantic/Reykjavik 64 -22;Atlantic/South_Georgia -54 -37;Atlantic/St_Helena -16 -6;Atlantic/Stanley -52 -58;Australia/ACT -34 151;Australia/Adelaide -35 139;Australia/Brisbane -27 153;Australia/Broken_Hill -32 141;Australia/Canberra -34 151;Australia/Currie -43 147;Australia/Darwin -12 131;Australia/Eucla -32 129;Australia/Hobart -43 147;Australia/LHI -32 159;Australia/Lindeman -20 149;Australia/Lord_Howe -32 159;Australia/Melbourne -38 145;Australia/NSW -34 151;Australia/North -12 131;Australia/Perth -32 116;Australia/Queensland -27 153;Australia/South -35 139;Australia/Sydney -34 151;Australia/Tasmania -43 147;Australia/Victoria -38 145;Australia/West -32 116;Australia/Yancowinna -32 141;Brazil/Acre -10 -68;Brazil/DeNoronha -4 -32;Brazil/East -24 -47;Brazil/West -3 -60;Canada/Atlantic 45 -64;Canada/Central 50 -97;Canada/Eastern 44 -79;Canada/Mountain 54 -113;Canada/Newfoundland 48 -53;Canada/Pacific 49 -123;Canada/Saskatchewan 50 -105;Canada/Yukon 61 -135;Chile/Continental -33 -71;Chile/EasterIsland -27 -109;Europe/Amsterdam 52 5;Europe/Andorra 42 2;Europe/Astrakhan 46 48;Europe/Athens 38 24;Europe/Belfast 52 0;Europe/Belgrade 45 20;Europe/Berlin 52 13;Europe/Bratislava 48 17;Europe/Brussels 51 4;Europe/Bucharest 44 26;Europe/Budapest 48 19;Europe/Busingen 48 9;Europe/Chisinau 47 29;Europe/Copenhagen 56 13;Europe/Dublin 53 -6;Europe/Gibraltar 36 -5;Europe/Guernsey 49 -3;Europe/Helsinki 60 25;Europe/Isle_of_Man 54 -4;Europe/Istanbul 41 29;Europe/Jersey 49 -2;Europe/Kaliningrad 55 20;Europe/Kiev 50 31;Europe/Kirov 59 50;Europe/Kyiv 50 31;Europe/Lisbon 39 -9;Europe/Ljubljana 46 15;Europe/London 52 0;Europe/Luxembourg 50 6;Europe/Madrid 40 -4;Europe/Malta 36 15;Europe/Mariehamn 60 20;Europe/Minsk 54 28;Europe/Monaco 44 7;Europe/Moscow 56 38;Europe/Nicosia 35 33;Europe/Oslo 60 11;Europe/Paris 49 2;Europe/Podgorica 42 19;Europe/Prague 50 14;Europe/Riga 57 24;Europe/Rome 42 12;Europe/Samara 53 50;Europe/San_Marino 44 12;Europe/Sarajevo 44 18;Europe/Saratov 52 46;Europe/Simferopol 45 34;Europe/Skopje 42 21;Europe/Sofia 43 23;Europe/Stockholm 59 18;Europe/Tallinn 59 25;Europe/Tirane 41 20;Europe/Tiraspol 47 29;Europe/Ulyanovsk 54 48;Europe/Uzhgorod 50 31;Europe/Vaduz 47 10;Europe/Vatican 42 12;Europe/Vienna 48 16;Europe/Vilnius 55 25;Europe/Volgograd 49 44;Europe/Warsaw 52 21;Europe/Zagreb 46 16;Europe/Zaporozhye 50 31;Europe/Zurich 47 9;Indian/Antananarivo -19 48;Indian/Chagos -7 72;Indian/Christmas -10 106;Indian/Cocos -12 97;Indian/Comoro -12 43;Indian/Kerguelen -49 70;Indian/Mahe -5 55;Indian/Maldives 4 74;Indian/Mauritius -20 58;Indian/Mayotte -13 45;Indian/Reunion -21 55;Mexico/BajaNorte 33 -117;Mexico/BajaSur 23 -106;Mexico/General 19 -99;Pacific/Apia -14 -172;Pacific/Auckland -37 175;Pacific/Bougainville -6 156;Pacific/Chatham -44 -177;Pacific/Chuuk 7 152;Pacific/Easter -27 -109;Pacific/Efate -18 168;Pacific/Enderbury -3 -172;Pacific/Fakaofo -9 -171;Pacific/Fiji -18 178;Pacific/Funafuti -9 179;Pacific/Galapagos -1 -90;Pacific/Gambier -23 -135;Pacific/Guadalcanal -10 160;Pacific/Guam 13 145;Pacific/Honolulu 21 -158;Pacific/Johnston 21 -158;Pacific/Kanton -3 -172;Pacific/Kiritimati 2 -157;Pacific/Kosrae 5 163;Pacific/Kwajalein 9 167;Pacific/Majuro 7 171;Pacific/Marquesas -9 -140;Pacific/Midway 28 -177;Pacific/Nauru -1 167;Pacific/Niue -19 -170;Pacific/Norfolk -29 168;Pacific/Noumea -22 166;Pacific/Pago_Pago -14 -171;Pacific/Palau 7 134;Pacific/Pitcairn -25 -130;Pacific/Pohnpei 7 158;Pacific/Ponape 7 158;Pacific/Port_Moresby -10 147;Pacific/Rarotonga -21 -160;Pacific/Saipan 15 146;Pacific/Samoa -14 -171;Pacific/Tahiti -18 -150;Pacific/Tarawa 1 173;Pacific/Tongatapu -21 -175;Pacific/Truk 7 152;Pacific/Wake 19 167;Pacific/Wallis -13 -176;Pacific/Yap 7 152;US/Alaska 61 -150;US/Aleutian 52 -177;US/Arizona 33 -112;US/Central 42 -88;US/East-Indiana 40 -86;US/Eastern 41 -74;US/Hawaii 21 -158;US/Indiana-Starke 41 -87;US/Michigan 42 -83;US/Mountain 40 -105;US/Pacific 34 -118;US/Samoa -14 -171;"

    const-string v1, ";"

    invoke-virtual {v1, p0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    const-string v2, " "

    invoke-virtual {p0, v2}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    invoke-virtual {v0, p0}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v3

    if-gez v3, :cond_0

    const/4 v0, 0x0

    return-object v0

    :cond_0
    invoke-virtual {p0}, Ljava/lang/String;->length()I

    move-result v4

    add-int/2addr v3, v4

    invoke-virtual {v0, v2, v3}, Ljava/lang/String;->indexOf(Ljava/lang/String;I)I

    move-result v2

    invoke-virtual {v0, v1, v2}, Ljava/lang/String;->indexOf(Ljava/lang/String;I)I

    move-result v1

    const/4 v4, 0x2

    new-array v4, v4, [D

    invoke-virtual {v0, v3, v2}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v3

    int-to-double v5, v3

    const/4 v3, 0x0

    aput-wide v5, v4, v3

    add-int/lit8 v2, v2, 0x1

    invoke-virtual {v0, v2, v1}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v0

    int-to-double v5, v0

    const/4 v0, 0x1

    aput-wide v5, v4, v0

    return-object v4
.end method

# the line for the log. v: planned so much brighter; ns x ISO of the viewfinder, red / blue, dioptres in focus
.method static say(FJDD)Ljava/lang/String;
    .locals 3

    const/4 v0, 0x6

    new-array v0, v0, [Ljava/lang/Object;

    invoke-static {}, LX96Day527;->height()D

    move-result-wide v1

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v1

    const/4 v2, 0x0

    aput-object v1, v0, v2

    long-to-double v1, p1

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v1

    const/4 v2, 0x1

    aput-object v1, v0, v2

    invoke-static {p3, p4}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v1

    const/4 v2, 0x2

    aput-object v1, v0, v2

    invoke-static {p5, p6}, LX96Corner502;->far(D)Ljava/lang/String;

    move-result-object v1

    const/4 v2, 0x3

    aput-object v1, v0, v2

    invoke-static {p0}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v1

    const/4 v2, 0x4

    aput-object v1, v0, v2

    const-string v1, "x96_day527_off.txt"

    const/4 v2, 0x5

    aput-object v1, v0, v2

    sget-object v1, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "X96_527 a room by day, too dark for outside with the sun %.0f degrees up (%.2e ns x ISO, red / blue %.2f, focus %s): planned %.1f of 255 brighter, our EV offset for rooms (off: %s)"

    invoke-static {v1, v2, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

# height of the sun in degrees. ms: the clock (UTC, since 1970); latitude, longitude
.method static sun(JDD)D
    .locals 10

    long-to-double v0, p0

    const-wide v2, 0x4194997000000000L

    div-double/2addr v0, v2

    const-wide v2, 0x40c566c000000000L

    sub-double/2addr v0, v2

    # mean anomaly
    const-wide v2, 0x3fef8a099930e901L

    mul-double/2addr v2, v0

    const-wide v4, 0x40765876c8b43958L

    add-double/2addr v2, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->toRadians(D)D

    move-result-wide v2

    # its place in the sky, along the ecliptic
    invoke-static {v2, v3}, Ljava/lang/Math;->sin(D)D

    move-result-wide v4

    const-wide v6, 0x3ffea3d70a3d70a4L

    mul-double/2addr v4, v6

    const-wide/high16 v6, 0x4000000000000000L

    mul-double/2addr v2, v6

    invoke-static {v2, v3}, Ljava/lang/Math;->sin(D)D

    move-result-wide v2

    const-wide v6, 0x3f947ae147ae147bL

    mul-double/2addr v2, v6

    add-double/2addr v2, v4

    const-wide v4, 0x3fef8a6c5512d6f2L

    mul-double/2addr v4, v0

    add-double/2addr v2, v4

    const-wide v4, 0x4071875810624dd3L

    add-double/2addr v2, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->toRadians(D)D

    move-result-wide v2

    # the tilt of the earth
    const-wide v4, -0x4167d73f4189623fL

    mul-double/2addr v4, v0

    const-wide v6, 0x403770624dd2f1aaL

    add-double/2addr v4, v6

    invoke-static {v4, v5}, Ljava/lang/Math;->toRadians(D)D

    move-result-wide v4

    invoke-static {v2, v3}, Ljava/lang/Math;->sin(D)D

    move-result-wide v6

    invoke-static {v2, v3}, Ljava/lang/Math;->cos(D)D

    move-result-wide v2

    invoke-static {v4, v5}, Ljava/lang/Math;->sin(D)D

    move-result-wide v8

    mul-double/2addr v8, v6

    invoke-static {v4, v5}, Ljava/lang/Math;->cos(D)D

    move-result-wide v4

    mul-double/2addr v4, v6

    invoke-static {v4, v5, v2, v3}, Ljava/lang/Math;->atan2(DD)D

    move-result-wide v2

    # v8: sine of the declination, v2: right ascension. The turn of the earth
    const-wide v4, 0x40768fc5362c398cL

    mul-double/2addr v0, v4

    const-wide v4, 0x4071875eb15e3164L

    add-double/2addr v0, v4

    add-double/2addr v0, p4

    invoke-static {v0, v1}, Ljava/lang/Math;->toRadians(D)D

    move-result-wide v0

    sub-double/2addr v0, v2

    invoke-static {v0, v1}, Ljava/lang/Math;->cos(D)D

    move-result-wide v0

    mul-double v2, v8, v8

    const-wide/high16 v4, 0x3ff0000000000000L

    sub-double/2addr v4, v2

    invoke-static {v4, v5}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v2

    mul-double/2addr v0, v2

    invoke-static {p2, p3}, Ljava/lang/Math;->toRadians(D)D

    move-result-wide v2

    invoke-static {v2, v3}, Ljava/lang/Math;->cos(D)D

    move-result-wide v4

    mul-double/2addr v0, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->sin(D)D

    move-result-wide v2

    mul-double/2addr v2, v8

    add-double/2addr v0, v2

    invoke-static {v0, v1}, Ljava/lang/Math;->asin(D)D

    move-result-wide v0

    invoke-static {v0, v1}, Ljava/lang/Math;->toDegrees(D)D

    move-result-wide v0

    return-wide v0
.end method
