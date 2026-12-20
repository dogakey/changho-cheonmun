// tools/bake_lang.py가 만든 파일이다. 손으로 고치지 않는다.
import Toybox.Lang;
import Toybox.WatchUi;

module LangRes {

    // 언어 번호: 0=한국어(기존 글꼴), 1=eng 2=jpn 3=chs 4=cht 5=spa 6=fre 7=deu 8=ita 9=por 10=rus 11=vie
    const COUNT = 12;

    function hanjiWd(lang as Number, i as Number) as ResourceId {
        switch (lang) {
            case 1: return [ Rez.Drawables.L01HW0, Rez.Drawables.L01HW1, Rez.Drawables.L01HW2, Rez.Drawables.L01HW3, Rez.Drawables.L01HW4, Rez.Drawables.L01HW5, Rez.Drawables.L01HW6 ][i];
            case 2: return [ Rez.Drawables.L02HW0, Rez.Drawables.L02HW1, Rez.Drawables.L02HW2, Rez.Drawables.L02HW3, Rez.Drawables.L02HW4, Rez.Drawables.L02HW5, Rez.Drawables.L02HW6 ][i];
            case 3: return [ Rez.Drawables.L03HW0, Rez.Drawables.L03HW1, Rez.Drawables.L03HW2, Rez.Drawables.L03HW3, Rez.Drawables.L03HW4, Rez.Drawables.L03HW5, Rez.Drawables.L03HW6 ][i];
            case 4: return [ Rez.Drawables.L04HW0, Rez.Drawables.L04HW1, Rez.Drawables.L04HW2, Rez.Drawables.L04HW3, Rez.Drawables.L04HW4, Rez.Drawables.L04HW5, Rez.Drawables.L04HW6 ][i];
            case 5: return [ Rez.Drawables.L05HW0, Rez.Drawables.L05HW1, Rez.Drawables.L05HW2, Rez.Drawables.L05HW3, Rez.Drawables.L05HW4, Rez.Drawables.L05HW5, Rez.Drawables.L05HW6 ][i];
            case 6: return [ Rez.Drawables.L06HW0, Rez.Drawables.L06HW1, Rez.Drawables.L06HW2, Rez.Drawables.L06HW3, Rez.Drawables.L06HW4, Rez.Drawables.L06HW5, Rez.Drawables.L06HW6 ][i];
            case 7: return [ Rez.Drawables.L07HW0, Rez.Drawables.L07HW1, Rez.Drawables.L07HW2, Rez.Drawables.L07HW3, Rez.Drawables.L07HW4, Rez.Drawables.L07HW5, Rez.Drawables.L07HW6 ][i];
            case 8: return [ Rez.Drawables.L08HW0, Rez.Drawables.L08HW1, Rez.Drawables.L08HW2, Rez.Drawables.L08HW3, Rez.Drawables.L08HW4, Rez.Drawables.L08HW5, Rez.Drawables.L08HW6 ][i];
            case 9: return [ Rez.Drawables.L09HW0, Rez.Drawables.L09HW1, Rez.Drawables.L09HW2, Rez.Drawables.L09HW3, Rez.Drawables.L09HW4, Rez.Drawables.L09HW5, Rez.Drawables.L09HW6 ][i];
            case 10: return [ Rez.Drawables.L10HW0, Rez.Drawables.L10HW1, Rez.Drawables.L10HW2, Rez.Drawables.L10HW3, Rez.Drawables.L10HW4, Rez.Drawables.L10HW5, Rez.Drawables.L10HW6 ][i];
            default: return [ Rez.Drawables.L11HW0, Rez.Drawables.L11HW1, Rez.Drawables.L11HW2, Rez.Drawables.L11HW3, Rez.Drawables.L11HW4, Rez.Drawables.L11HW5, Rez.Drawables.L11HW6 ][i];
        }
    }

    function orlojWd(lang as Number, i as Number) as ResourceId {
        switch (lang) {
            case 1: return [ Rez.Drawables.L01OW0, Rez.Drawables.L01OW1, Rez.Drawables.L01OW2, Rez.Drawables.L01OW3, Rez.Drawables.L01OW4, Rez.Drawables.L01OW5, Rez.Drawables.L01OW6 ][i];
            case 2: return [ Rez.Drawables.L02OW0, Rez.Drawables.L02OW1, Rez.Drawables.L02OW2, Rez.Drawables.L02OW3, Rez.Drawables.L02OW4, Rez.Drawables.L02OW5, Rez.Drawables.L02OW6 ][i];
            case 3: return [ Rez.Drawables.L03OW0, Rez.Drawables.L03OW1, Rez.Drawables.L03OW2, Rez.Drawables.L03OW3, Rez.Drawables.L03OW4, Rez.Drawables.L03OW5, Rez.Drawables.L03OW6 ][i];
            case 4: return [ Rez.Drawables.L04OW0, Rez.Drawables.L04OW1, Rez.Drawables.L04OW2, Rez.Drawables.L04OW3, Rez.Drawables.L04OW4, Rez.Drawables.L04OW5, Rez.Drawables.L04OW6 ][i];
            case 5: return [ Rez.Drawables.L05OW0, Rez.Drawables.L05OW1, Rez.Drawables.L05OW2, Rez.Drawables.L05OW3, Rez.Drawables.L05OW4, Rez.Drawables.L05OW5, Rez.Drawables.L05OW6 ][i];
            case 6: return [ Rez.Drawables.L06OW0, Rez.Drawables.L06OW1, Rez.Drawables.L06OW2, Rez.Drawables.L06OW3, Rez.Drawables.L06OW4, Rez.Drawables.L06OW5, Rez.Drawables.L06OW6 ][i];
            case 7: return [ Rez.Drawables.L07OW0, Rez.Drawables.L07OW1, Rez.Drawables.L07OW2, Rez.Drawables.L07OW3, Rez.Drawables.L07OW4, Rez.Drawables.L07OW5, Rez.Drawables.L07OW6 ][i];
            case 8: return [ Rez.Drawables.L08OW0, Rez.Drawables.L08OW1, Rez.Drawables.L08OW2, Rez.Drawables.L08OW3, Rez.Drawables.L08OW4, Rez.Drawables.L08OW5, Rez.Drawables.L08OW6 ][i];
            case 9: return [ Rez.Drawables.L09OW0, Rez.Drawables.L09OW1, Rez.Drawables.L09OW2, Rez.Drawables.L09OW3, Rez.Drawables.L09OW4, Rez.Drawables.L09OW5, Rez.Drawables.L09OW6 ][i];
            case 10: return [ Rez.Drawables.L10OW0, Rez.Drawables.L10OW1, Rez.Drawables.L10OW2, Rez.Drawables.L10OW3, Rez.Drawables.L10OW4, Rez.Drawables.L10OW5, Rez.Drawables.L10OW6 ][i];
            default: return [ Rez.Drawables.L11OW0, Rez.Drawables.L11OW1, Rez.Drawables.L11OW2, Rez.Drawables.L11OW3, Rez.Drawables.L11OW4, Rez.Drawables.L11OW5, Rez.Drawables.L11OW6 ][i];
        }
    }

    function angbuWd(lang as Number, i as Number) as ResourceId {
        switch (lang) {
            case 1: return [ Rez.Drawables.L01AW0, Rez.Drawables.L01AW1, Rez.Drawables.L01AW2, Rez.Drawables.L01AW3, Rez.Drawables.L01AW4, Rez.Drawables.L01AW5, Rez.Drawables.L01AW6 ][i];
            case 2: return [ Rez.Drawables.L02AW0, Rez.Drawables.L02AW1, Rez.Drawables.L02AW2, Rez.Drawables.L02AW3, Rez.Drawables.L02AW4, Rez.Drawables.L02AW5, Rez.Drawables.L02AW6 ][i];
            case 3: return [ Rez.Drawables.L03AW0, Rez.Drawables.L03AW1, Rez.Drawables.L03AW2, Rez.Drawables.L03AW3, Rez.Drawables.L03AW4, Rez.Drawables.L03AW5, Rez.Drawables.L03AW6 ][i];
            case 4: return [ Rez.Drawables.L04AW0, Rez.Drawables.L04AW1, Rez.Drawables.L04AW2, Rez.Drawables.L04AW3, Rez.Drawables.L04AW4, Rez.Drawables.L04AW5, Rez.Drawables.L04AW6 ][i];
            case 5: return [ Rez.Drawables.L05AW0, Rez.Drawables.L05AW1, Rez.Drawables.L05AW2, Rez.Drawables.L05AW3, Rez.Drawables.L05AW4, Rez.Drawables.L05AW5, Rez.Drawables.L05AW6 ][i];
            case 6: return [ Rez.Drawables.L06AW0, Rez.Drawables.L06AW1, Rez.Drawables.L06AW2, Rez.Drawables.L06AW3, Rez.Drawables.L06AW4, Rez.Drawables.L06AW5, Rez.Drawables.L06AW6 ][i];
            case 7: return [ Rez.Drawables.L07AW0, Rez.Drawables.L07AW1, Rez.Drawables.L07AW2, Rez.Drawables.L07AW3, Rez.Drawables.L07AW4, Rez.Drawables.L07AW5, Rez.Drawables.L07AW6 ][i];
            case 8: return [ Rez.Drawables.L08AW0, Rez.Drawables.L08AW1, Rez.Drawables.L08AW2, Rez.Drawables.L08AW3, Rez.Drawables.L08AW4, Rez.Drawables.L08AW5, Rez.Drawables.L08AW6 ][i];
            case 9: return [ Rez.Drawables.L09AW0, Rez.Drawables.L09AW1, Rez.Drawables.L09AW2, Rez.Drawables.L09AW3, Rez.Drawables.L09AW4, Rez.Drawables.L09AW5, Rez.Drawables.L09AW6 ][i];
            case 10: return [ Rez.Drawables.L10AW0, Rez.Drawables.L10AW1, Rez.Drawables.L10AW2, Rez.Drawables.L10AW3, Rez.Drawables.L10AW4, Rez.Drawables.L10AW5, Rez.Drawables.L10AW6 ][i];
            default: return [ Rez.Drawables.L11AW0, Rez.Drawables.L11AW1, Rez.Drawables.L11AW2, Rez.Drawables.L11AW3, Rez.Drawables.L11AW4, Rez.Drawables.L11AW5, Rez.Drawables.L11AW6 ][i];
        }
    }

    function seal(lang as Number, i as Number) as ResourceId {
        switch (lang) {
            case 1: return [ Rez.Drawables.L01SL0, Rez.Drawables.L01SL1, Rez.Drawables.L01SL2, Rez.Drawables.L01SL3, Rez.Drawables.L01SL4, Rez.Drawables.L01SL5 ][i];
            case 2: return [ Rez.Drawables.L02SL0, Rez.Drawables.L02SL1, Rez.Drawables.L02SL2, Rez.Drawables.L02SL3, Rez.Drawables.L02SL4, Rez.Drawables.L02SL5 ][i];
            case 3: return [ Rez.Drawables.L03SL0, Rez.Drawables.L03SL1, Rez.Drawables.L03SL2, Rez.Drawables.L03SL3, Rez.Drawables.L03SL4, Rez.Drawables.L03SL5 ][i];
            case 4: return [ Rez.Drawables.L04SL0, Rez.Drawables.L04SL1, Rez.Drawables.L04SL2, Rez.Drawables.L04SL3, Rez.Drawables.L04SL4, Rez.Drawables.L04SL5 ][i];
            case 5: return [ Rez.Drawables.L05SL0, Rez.Drawables.L05SL1, Rez.Drawables.L05SL2, Rez.Drawables.L05SL3, Rez.Drawables.L05SL4, Rez.Drawables.L05SL5 ][i];
            case 6: return [ Rez.Drawables.L06SL0, Rez.Drawables.L06SL1, Rez.Drawables.L06SL2, Rez.Drawables.L06SL3, Rez.Drawables.L06SL4, Rez.Drawables.L06SL5 ][i];
            case 7: return [ Rez.Drawables.L07SL0, Rez.Drawables.L07SL1, Rez.Drawables.L07SL2, Rez.Drawables.L07SL3, Rez.Drawables.L07SL4, Rez.Drawables.L07SL5 ][i];
            case 8: return [ Rez.Drawables.L08SL0, Rez.Drawables.L08SL1, Rez.Drawables.L08SL2, Rez.Drawables.L08SL3, Rez.Drawables.L08SL4, Rez.Drawables.L08SL5 ][i];
            case 9: return [ Rez.Drawables.L09SL0, Rez.Drawables.L09SL1, Rez.Drawables.L09SL2, Rez.Drawables.L09SL3, Rez.Drawables.L09SL4, Rez.Drawables.L09SL5 ][i];
            case 10: return [ Rez.Drawables.L10SL0, Rez.Drawables.L10SL1, Rez.Drawables.L10SL2, Rez.Drawables.L10SL3, Rez.Drawables.L10SL4, Rez.Drawables.L10SL5 ][i];
            default: return [ Rez.Drawables.L11SL0, Rez.Drawables.L11SL1, Rez.Drawables.L11SL2, Rez.Drawables.L11SL3, Rez.Drawables.L11SL4, Rez.Drawables.L11SL5 ][i];
        }
    }

    // 앙부일구 요일 스프라이트 좌상단 [x, y]
    function angbuWdPos(lang as Number, i as Number) as Array<Number> {
        switch (lang) {
            case 1: return [ [155, 311], [150, 309], [155, 311], [150, 309], [152, 310], [159, 312], [157, 312] ][i] as Array<Number>;
            case 2: return [ [160, 299], [154, 299], [153, 299], [152, 300], [153, 300], [152, 299], [153, 300] ][i] as Array<Number>;
            case 3: return [ [161, 299], [153, 314], [154, 305], [153, 301], [156, 299], [153, 301], [152, 300] ][i] as Array<Number>;
            case 4: return [ [161, 299], [153, 314], [154, 305], [153, 301], [156, 299], [153, 301], [152, 300] ][i] as Array<Number>;
            case 5: return [ [152, 310], [154, 311], [151, 311], [156, 312], [157, 313], [158, 312], [157, 313] ][i] as Array<Number>;
            case 6: return [ [154, 309], [154, 309], [150, 308], [151, 308], [156, 310], [153, 309], [153, 309] ][i] as Array<Number>;
            case 7: return [ [157, 309], [150, 306], [160, 309], [156, 308], [154, 307], [157, 308], [158, 309] ][i] as Array<Number>;
            case 8: return [ [150, 309], [154, 311], [151, 310], [152, 310], [157, 313], [154, 310], [157, 312] ][i] as Array<Number>;
            case 9: return [ [152, 309], [157, 312], [155, 311], [154, 312], [157, 313], [157, 312], [157, 312] ][i] as Array<Number>;
            case 10: return [ [156, 307], [151, 306], [156, 308], [157, 310], [154, 307], [154, 307], [156, 310] ][i] as Array<Number>;
            default: return [ [153, 308], [156, 307], [156, 307], [156, 307], [156, 307], [156, 307], [156, 307] ][i] as Array<Number>;
        }
    }
}
