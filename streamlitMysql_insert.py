import streamlit as st
import pymysql 
import pandas as pd

st.title("사용자 추가(userTable, id는 4자리 문자)")

#입력창
name=st.text_input("이름 입력")
email=st.text_input("이메일 입력")
birthyear=st.number_input("출생연도 입력", min_value=1900,max_value=2100,step=1)

if st.button("저장하기"):
    if not name.strip() or not email.strip():
        st.warning("⚠️이름과 이메일은 필수입니다!")
    else:
        try:
            '''
            conn=pymysql.connect(
                host='localhost', user='root', password='1111', database='sqldb',charset='utf8'
            )
            '''
            conn = pymysql.connect(
                host=st.secrets["DB_HOST"],
                user=st.secrets["DB_USER"],
                password=st.secrets["DB_PASSWORD"],
                database=st.secrets["DB_NAME"],
                charset="utf8"
            )

            cur=conn.cursor()

            #1) 현재 최대 id 조회 (숫자로 변환 후 +1)
            cur.execute("SELECT MAX(CAST(id AS UNSIGNED)) FROM userTable")
            result=cur.fetchone()
            max_id=result[0] if result and result[0] is not None else 0
            next_id=str(max_id+1).zfill(4) #'0001','0002' 형태

            #2) insert 실행
            sql="INSERT INTO userTable (id,userName, email, birthyear)\
                VALUES (%s,%s,%s,%s)"
            cur.execute(sql,(next_id,name,email,birthyear))
            conn.commit()

            st.success(f"ID={next_id},이름={name} 저장 완료! 🎉")

            #3) 저장된 데이터 확인
            cur.execute("SELECT id, UserName, email, birthyear FROM userTable ORDER BY id")
            rows=cur.fetchall()
            if rows:
                df=pd.DataFrame(rows,columns=["id","userNAme","email","birthyear"])
                st.write("### 현재 저장된 사용자 목록")
                st.dataframe(df)
            else:
                st.info("데이블이 비어 있습니다")

        except Exception as e:
            st.error(f"❌오류 발생: {e}")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass